import requests
from app.config import COINGECKO_BASE_URL

SYMBOL_TO_ID = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "SOL": "solana",
    "TON": "the-open-network",
    "DOGE": "dogecoin",
    "XRP": "ripple",
}

def get_coin_id(symbol):
    return SYMBOL_TO_ID.get(symbol.upper())

def get_price_usd(symbol):
    coin_id = get_coin_id(symbol)
    if not coin_id:
        return None
    url = f"{COINGECKO_BASE_URL}/simple/price"
    params = {"ids": coin_id, "vs_currencies": "usd", "include_24hr_change": "true"}
    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()
    data = r.json()
    if coin_id not in data:
        return None
    item = data[coin_id]
    return {
        "symbol": symbol.upper(),
        "coin_id": coin_id,
        "usd": item["usd"],
        "change_24h": item.get("usd_24h_change"),
    }