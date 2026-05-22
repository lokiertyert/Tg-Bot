import time
from app.bot_api import get_updates
from app.handlers import handle_message

def run_polling():
    offset = None
    while True:
        try:
            updates = get_updates(offset=offset, timeout=30)
            for update in updates:
                offset = update["update_id"] + 1
                if "message" in update:
                    handle_message(update["message"])
        except Exception:
            time.sleep(3)