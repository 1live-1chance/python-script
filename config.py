import os
from dotenv import load_dotenv

load_dotenv()

ADMIN_URL = "https://ваш-сайт.ру/bitrix/admin/iblock_element_admin.php?IBLOCK_ID=1"

# Индекс фильтра, ПОСЛЕ которого начинать скрывать (нумерация с 0)
# Пример: чтобы скрывать всё после 3-го фильтра, укажите 2
START_AFTER_INDEX = 2

BATCH_SIZE = 10
DELAY_AFTER_SAVE = 3

LOGIN = os.getenv("BITRIX_LOGIN")
PASSWORD = os.getenv("BITRIX_PASSWORD")