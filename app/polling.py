import time
import logging
import requests
from app.config import POLLING_TIMEOUT
from app.bot_api import get_updates
from app.handlers import handle_message
logger = logging.getLogger(__name__)

def run_polling():
    offset = None
    while True:
        try:
            updates = get_updates(offset=offset, timeout=POLLING_TIMEOUT)
            for update in updates:
                offset = update["update_id"] + 1
                if "message" in update:
                    handle_message(update["message"])
        except requests.exceptions.ProxyError:
            logger.exception("Telegram polling proxy error")
            time.sleep(3)

        except requests.exceptions.Timeout:
            logger.exception("Telegram polling timeout")
            time.sleep(3)

        except requests.exceptions.ConnectionError:
            logger.exception("Telegram polling connection error")
            time.sleep(3)

        except requests.exceptions.HTTPError:
            logger.exception("Telegram polling HTTP error")
            time.sleep(3)

        except requests.exceptions.RequestException:
            logger.exception("Telegram polling request error")
            time.sleep(3)

        except Exception:
            logger.exception("Unexpected polling error")
            time.sleep(3)