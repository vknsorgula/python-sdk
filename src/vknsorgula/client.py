"""VKN Sorgula API istemcisi."""

import re
from typing import Any, Dict, Optional

import requests

from . import __version__
from .exceptions import (
    ApiError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)

_VKN_RE = re.compile(r"^\d{10,11}$")


class VknSorgula:
    """VKN Sorgula API istemcisi.

    Ornek:
        >>> from vknsorgula import VknSorgula
        >>> client = VknSorgula("YOUR_API_KEY")
        >>> company = client.company("0123456789")
        >>> print(company["unvan"])
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://vknsorgula.net",
        timeout: int = 15,
    ) -> None:
        if not api_key:
            raise ValueError("API anahtari bos olamaz.")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._session = requests.Session()
        self._session.headers.update(
            {
                "Authorization": f"Bearer {api_key}",
                "Accept": "application/json",
                "User-Agent": f"vknsorgula-python-sdk/{__version__}",
            }
        )

    def company(self, vkn: str) -> Dict[str, Any]:
        """VKN ile firma sorgular.

        Args:
            vkn: 10-11 haneli Vergi Kimlik Numarasi.

        Returns:
            Firma verisi (``data`` alani).
        """
        if not _VKN_RE.match(str(vkn)):
            raise ValidationError("Gecersiz VKN formati (10-11 rakam olmali).", 400)
        data = self._request("/api/v1/company", {"vkn": vkn})
        return data.get("data", {})

    def quota(self) -> Dict[str, Any]:
        """Kota bilgisini doner."""
        data = self._request("/api/v1/quota")
        return data.get("quota", {})

    def _request(
        self, path: str, params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        url = self.base_url + path
        try:
            resp = self._session.get(url, params=params, timeout=self.timeout)
        except requests.RequestException as exc:
            raise ApiError(f"HTTP istegi basarisiz: {exc}") from exc

        try:
            data = resp.json()
        except ValueError as exc:
            raise ApiError("Gecersiz JSON yaniti.", resp.status_code) from exc

        self._raise_for_status(resp.status_code, data)
        return data

    @staticmethod
    def _raise_for_status(status: int, data: Dict[str, Any]) -> None:
        if 200 <= status < 300:
            return
        message = data.get("error", "Bilinmeyen API hatasi.")
        if status == 400:
            raise ValidationError(message, status)
        if status == 401:
            raise AuthenticationError(message, status)
        if status == 404:
            raise NotFoundError(message, status)
        if status == 429:
            raise RateLimitError(message, status)
        raise ApiError(message, status)
