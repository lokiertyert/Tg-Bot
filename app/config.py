import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
COINGECKO_BASE_URL = "https://api.coingecko.com/api/v3"
POLLING_TIMEOUT = 30
CHECK_INTERVAL = 60