import threading

from logging_config import setup_logging
from app.polling import run_polling
from app.services.alert_worker import alert_worker
from app.storage.alert_repo import init_db

def main():
    setup_logging()
    init_db()

    t = threading.Thread(target=alert_worker, daemon=True)
    t.start()
    
    run_polling()

if __name__ == "__main__":
    main()