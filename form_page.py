from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """Этот класс представляет страницу оформления заказа"""

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver) -> None:
        """Инициализирует объект страницы"""
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def fill_form(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Ожидает появление полей (First_name), (Last_name) и (Zip) и вводит
        в них переданные данные, затем нажимает на кнопку (Continue)"""
        self.wait.until(
            EC.presence_of_element_located(self.FIRST_NAME_INPUT)
        ).send_keys(first_name)
        self.wait.until(EC.presence_of_element_located(self.LAST_NAME_INPUT)).send_keys(
            last_name
        )
        self.wait.until(
            EC.presence_of_element_located(self.POSTAL_CODE_INPUT)
        ).send_keys(postal_code)
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON)).click()

    def get_total(self) -> str:
        """Возвращает итоговую стоимость"""
        total = self.wait.until(EC.presence_of_element_located(self.TOTAL_LABEL))
        return total.text
