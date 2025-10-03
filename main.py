from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import ADMIN_URL
from bitrix_admin import BitrixAdmin
import config

def main():
    print("Запуск скрипта скрытия фильтров...")

    options = Options()
    # options.add_argument("--headless")  # раскомментируйте для фонового режима
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get(ADMIN_URL)

        bitrix = BitrixAdmin(driver, config)
        bitrix.login_if_needed()
        bitrix.wait_for_filters()

        rows = bitrix.get_filter_rows()
        start_index = bitrix.find_start_index(rows)
        bitrix.hide_filters_after(start_index)

        input("\nГотово! Нажмите Enter, чтобы закрыть браузер...")

    except Exception as e:
        print(f"Ошибка: {e}")
        input("Нажмите Enter для выхода...")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()