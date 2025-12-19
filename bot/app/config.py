import os
from datetime import datetime, timedelta

BOT_TOKEN = os.getenv('BOT_TOKEN')
ROOT_NAME = os.getenv("ROOT_USERNAME_DB")
ROOT_PASSWORD = os.getenv("ROOT_PASSWORD_DB")
DB_URL = f"postgresql+asyncpg://{ROOT_NAME}:{ROOT_PASSWORD}@postgres:5432/petdb"