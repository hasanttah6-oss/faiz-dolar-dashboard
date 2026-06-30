import requests


def tcmb_test():
    url = "https://evds2.tcmb.gov.tr"

    response = requests.get(url, timeout=10)

    print("Durum kodu:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("İlk 100 karakter:")
    print(response.text[:100])