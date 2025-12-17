import os
from dotenv import load_dotenv


load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_USER = os.getenv("ADMIN_USER")
ADMIN_PASS = os.getenv("ADMIN_PASS")
TIMEZONE = os.getenv("TIMEZONE", "America/Sao_Paulo")
MAX_MSG_HORA = int(os.getenv("MAX_MSG_HORA", 20))