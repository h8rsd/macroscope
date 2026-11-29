import requests


CME_URL = (
    "https://www.cmegroup.com/CmeWS/mvc/quotes/v2/"
    "contracts-by-number?isProtected&_t=1785768046381"
)


def get_cme_volume():
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/150.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "Referer": "https://www.cmegroup.com/markets/fx/g10/euro-fx.volume.html",
        "Origin": "https://www.cmegroup.com",
    }

    payload = {
        "productIds": ["58"],
        "contractsNumber": [1],
        "type": "VOLUME",
        "showQuarterly": [0]
    }

    response = requests.post(
        CME_URL,
        headers=headers,
        json=payload,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    contract = data[0]

    return {
        "source": "CME",
        "instrument": "EURUSD",
        "contract": contract["quoteCode"],
        "expiration": contract["expirationMonth"],
        "price": float(contract["last"]),
        "volume": int(contract["volume"]),
        "market_timestamp": contract["updated"]
    }
