import os
from dotenv import load_dotenv

load_dotenv()

# URL страницы списка элементов в админке Битрикс
ADMIN_URL = "https://ваш-сайт.ру/bitrix/admin/iblock_element_admin.php?IBLOCK_ID=1"

# Название фильтра, ПОСЛЕ которого начинать скрывать
START_AFTER_FILTER_NAME = "Дата создания"

# Сколько фильтров скрывать за один проход перед сохранением
BATCH_SIZE = 10

# Задержка после сохранения (сек)
DELAY_AFTER_SAVE = 3

# Данные авторизации (берутся из .env)
LOGIN = os.getenv("BITRIX_LOGIN")
PASSWORD = os.getenv("BITRIX_PASSWORD")