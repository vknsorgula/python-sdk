import os

from vknsorgula import ApiError, VknSorgula

client = VknSorgula(os.environ.get("VKN_API_KEY", "YOUR_API_KEY"))

try:
    company = client.company("0123456789")
    print(company)
except ApiError as exc:
    print("Hata:", exc.message)
