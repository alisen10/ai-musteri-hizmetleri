import os
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

class Config:
    # --- Flask ayarları ---
    SECRET_KEY = os.getenv("SECRET_KEY")
    DEBUG = os.getenv("DEBUG", "False").lower() == "false"

    # --- LLM ayarları ---
    LLM_API_URL = os.getenv("LLM_API_URL")

    # --- Veritabanı ayarları ---
    ISP_DB = {
        "host": os.getenv("ISP_DB_HOST"),
        "dbname": os.getenv("ISP_DB_NAME"),
        "user": os.getenv("ISP_DB_USER"),
        "password": os.getenv("ISP_DB_PASS")
    }

    GENERAL_DB = {
        "host": os.getenv("GENERAL_DB_HOST"),
        "dbname": os.getenv("GENERAL_DB_NAME"),
        "user": os.getenv("GENERAL_DB_USER"),
        "password": os.getenv("GENERAL_DB_PASS")
    }

    MODEM_DB = {
        "host": os.getenv("MODEM_DB_HOST"),
        "dbname": os.getenv("MODEM_DB_NAME"),
        "user": os.getenv("MODEM_DB_USER"),
        "password": os.getenv("MODEM_DB_PASS")
    }

    SUPPORT_DB = {
        "host": os.getenv("SUPPORT_DB_HOST"),
        "dbname": os.getenv("SUPPORT_DB_NAME"),
        "user": os.getenv("SUPPORT_DB_USER"),
        "password": os.getenv("SUPPORT_DB_PASS")
    }
