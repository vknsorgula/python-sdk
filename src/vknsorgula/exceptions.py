"""VKN Sorgula API istisnalari."""


class ApiError(Exception):
    """Tum API hatalari icin taban sinif."""

    def __init__(self, message: str, status: int = 0) -> None:
        super().__init__(message)
        self.message = message
        self.status = status


class ValidationError(ApiError):
    """Gecersiz istek (400)."""


class AuthenticationError(ApiError):
    """Gecersiz / eksik API anahtari (401)."""


class NotFoundError(ApiError):
    """Firma bulunamadi (404)."""


class RateLimitError(ApiError):
    """Rate limit veya kota asildi (429)."""
