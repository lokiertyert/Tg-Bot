import time
import logging
import sqlite3

import requests
from app.config import CHECK_INTERVAL
from app.services.alert_service import check_alerts
from app.bot_api import send_message


logger = logging.getLogger(__name__)

def alert_worker():
    while True:
        try:
            triggered = check_alerts()
            
        except requests.exceptions.RequestException:
            logger.exception("Network error while checking alerts")
            time.sleep(CHECK_INTERVAL)
            continue

        except sqlite3.Error:
            logger.exception("Database error while checking alerts")
            time.sleep(CHECK_INTERVAL)
            continue

        except Exception:
            logger.exception("Unexpected error while checking alerts")
            time.sleep(CHECK_INTERVAL)
            continue
            
        for alert, current in triggered:
            try:
                send_message(
                    alert["chat_id"],
                    f'Сработало уведомление #{alert["id"]}: цена на {alert["symbol"]} стала больше чем ${current:.4f}'
                )
            except requests.exceptions.RequestException:
                logger.exception(
                    "Failed to send alert notification. alert_id=%s chat_id=%s",
                    alert.get("id"),
                    alert.get("chat_id"),
                )

            except Exception:
                logger.exception(
                    "Unexpected error while sending alert notification. alert_id=%s chat_id=%s",
                    alert.get("id"),
                    alert.get("chat_id"),
                )

        time.sleep(CHECK_INTERVAL)