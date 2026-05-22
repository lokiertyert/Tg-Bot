from app.storage.alert_repo import get_all, remove_alert_by_id
from app.services.crypto_service import get_price_usd

def check_alerts():
    triggered = []
    for alert in get_all():
        price = get_price_usd(alert["symbol"])
        if not price:
            continue
        current = price["usd"]
        if current >= alert["target_price"]:
            triggered.append((alert, current))
            remove_alert_by_id(alert["id"])
    return triggered