import requests
from app.config import BOT_TOKEN

BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

def get_updates(offset=None, timeout=30):
    params = {"timeout": timeout}
    if offset is not None:
        params["offset"] = offset
    r = requests.get(f"{BASE_URL}/getUpdates", params=params, timeout=timeout + 10)
    r.raise_for_status()
    return r.json()["result"]

def send_message(chat_id, text, reply_to_message_id=None):
    data = {"chat_id": chat_id, "text": text}
    if reply_to_message_id:
        data["reply_to_message_id"] = reply_to_message_id
    r = requests.post(f"{BASE_URL}/sendMessage", data=data, timeout=15)
    r.raise_for_status()
    return r.json()