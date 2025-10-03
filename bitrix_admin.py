import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BitrixAdmin:
    def __init__(self, driver, config):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.config = config

    def login_if_needed(self):
        url = self.driver.current_url
        if "auth" in url or "login" in url.lower():
            print("Требуется авторизация...")
            self.wait.until(EC.presence_of_element_located((By.NAME, "AUTH_FORM")))

            self.driver.find_element(By.NAME, "USER_LOGIN").send_keys(self.config.LOGIN)
            self.driver.find_element(By.NAME, "USER_PASSWORD").send_keys(self.config.PASSWORD)
            submit = self.driver.find_element(By.CSS_SELECTOR, 'input[type="submit"], button[type="submit"]')
            submit.click()
            time.sleep(2)

            if "auth" in self.driver.current_url:
                raise Exception("Ошибка авторизации. Проверьте логин/пароль в .env")

    def wait_for_filters(self):
        print("Ожидание загрузки фильтров...")
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".adm-filter tr, .filter-settings tr")))

    def get_filter_rows(self):
        return self.driver.find_elements(By.CSS_SELECTOR, ".adm-filter tr, .filter-settings tr")

    def hide_filters_after_index(self, start_index):
        all_rows = self.get_filter_rows()
        total_rows = len(all_rows)

        if start_index < 0 or start_index >= total_rows:
            raise ValueError(f"Неверный индекс: {start_index}. Допустимый диапазон: 0–{total_rows - 1}")

        rows_to_hide = all_rows[start_index + 1:]
        total = len(rows_to_hide)
        print(f"Всего фильтров на странице: {total_rows}")
        print(f"Индекс начала скрытия: {start_index} (фильтр №{start_index + 1})")
        print(f"Будет скрыто: {total} фильтров.")

        processed = 0
        for row in rows_to_hide:
            try:
                hide_btn = row.find_element(
                    By.CSS_SELECTOR,
                    ".adm-filter-hide, [data-role='hide'], .main-ui-control-visibility"
                )
                if hide_btn.is_displayed():
                    hide_btn.click()
                    processed += 1
                    print(f"Скрыт фильтр #{processed}")

                    if processed % self.config.BATCH_SIZE == 0:
                        self.save_filters()
                        time.sleep(self.config.DELAY_AFTER_SAVE)

            except Exception as e:
                print(f"Пропущен фильтр: {e}")
                continue

        if processed % self.config.BATCH_SIZE != 0:
            self.save_filters()

        print(f"Всего скрыто: {processed} фильтров.")

    def save_filters(self):
        try:
            save_btn = self.driver.find_element(
                By.CSS_SELECTOR,
                "input[type='submit'][value*='Сохранить'], "
                "button:contains('Сохранить'), "
                ".adm-btn-save, "
                ".ui-btn-primary"
            )
            save_btn.click()
            print("Нажата кнопка 'Сохранить'")
        except:
            print("Кнопка сохранения не найдена — возможно, используется авто-сохранение.")