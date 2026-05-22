import requests
from app.config import COINGECKO_BASE_URL


def get_price_usd(symbol: str):
    symbol = symbol.strip().lower()

    if not symbol:
        return None
    
    url = f"{COINGECKO_BASE_URL}/simple/price"
    params = {"symbols": symbol, "vs_currencies": "usd", "include_24hr_change": "true"}

    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()

    data = r.json()

    if symbol not in data:
        return None
    
    item = data[symbol]

    return {
        "symbol": symbol.upper(),
        "usd": item["usd"],
        "change_24h": item.get("usd_24h_change"),
    }