# Bitrix Filter Hider

Автоматическое скрытие фильтров в админке 1С-Битрикс после заданного.

## Требования
- Python 3.7+
- Google Chrome

## Установка
1. Установите зависимости:
   ```bash
   pip install -r requirements.txt

2. Создайте файл .env:
   BITRIX_LOGIN=ваш_логин
   BITRIX_PASSWORD=ваш_пароль

3. Отредактируйте config.py:
   ADMIN_URL — ссылка на список элементов
   START_AFTER_FILTER_NAME — название фильтра, после которого скрывать

# Запуск
   python main.py

Скрипт откроет браузер, зайдёт в админку и начнёт скрывать фильтры.