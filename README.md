# VKN Sorgula — Python SDK

[VKN Sorgula](https://vknsorgula.net) API icin resmi Python istemcisi.

## Kurulum

```bash
pip install vknsorgula
```

Gereksinim: Python 3.8+

## Kullanim

```python
from vknsorgula import VknSorgula, NotFoundError

client = VknSorgula("YOUR_API_KEY")

try:
    company = client.company("0123456789")
    print(company["unvan"])          # ORNEK FIRMA A.S.
    print(company["vergi_dairesi"])  # KADIKOY
except NotFoundError:
    print("Firma bulunamadi.")
```

### Kota bilgisi

```python
quota = client.quota()
print(quota["remaining"])
```

### Yapilandirma

```python
client = VknSorgula(
    "YOUR_API_KEY",
    base_url="https://vknsorgula.net",
    timeout=15,
)
```

## Istisnalar

| Sinif | HTTP | Aciklama |
|-------|------|----------|
| `ValidationError` | 400 | Gecersiz VKN formati |
| `AuthenticationError` | 401 | Gecersiz / eksik API anahtari |
| `NotFoundError` | 404 | Firma bulunamadi |
| `RateLimitError` | 429 | Rate limit veya kota asildi |
| `ApiError` | 5xx | Sunucu hatasi (taban sinif) |

## Lisans

MIT
