import threading
import time
from app.polling import run_polling
from app.services.alert_service import check_alerts
from app.bot_api import send_message
from app.storage.alert_repo import init_db

def alert_worker():
    while True:
        try:
            triggered = check_alerts()
            for alert, current in triggered:
                send_message(
                    alert["chat_id"],
                    f'Сработало уведомление #{alert["id"]}: цена на {alert["symbol"]} стала больше чем ${current:.4f}'
                )
        except Exception:
            pass
        time.sleep(60)

if __name__ == "__main__":
    init_db()
    t = threading.Thread(target=alert_worker, daemon=True)
    t.start()
    run_polling()