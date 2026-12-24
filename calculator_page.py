from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Этот класс представляет страницу медленного калькулятора"""

    DELAY_INPUT = (By.ID, "delay")
    BUTTON_SEVEN = (By.XPATH, "//div[@class='keys']/span[contains(., '7')]")
    BUTTON_PLUS = (By.XPATH, "//div[@class='keys']/span[contains(., '+')]")
    BUTTON_EIGHT = (By.XPATH, "//div[@class='keys']/span[contains(., '8')]")
    BUTTON_EQUALS = (By.XPATH, "//div[@class='keys']/span[contains(., '=')]")
    RESULT_FIELD = (By.CLASS_NAME, "screen")

    def __init__(self, driver) -> None:
        """Инициализирует объект страницы"""
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 50)

    def open_calculator(self) -> None:
        """Открывает страницу калькулятора в браузере"""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
        )

    def set_delay(self) -> None:
        """Ждет появления поля по локатору DELAY_INPUT,
        очищает его и вводит в поле задержки значение 45"""
        delay_input = self.wait.until(EC.presence_of_element_located(self.DELAY_INPUT))
        delay_input.clear()
        delay_input.send_keys("45")

    def click_button(self) -> None:
        """Нажимает кнопки калькулятора для вычисления 7+8 ="""
        self.driver.find_element(*self.BUTTON_SEVEN).click()
        self.driver.find_element(*self.BUTTON_PLUS).click()
        self.driver.find_element(*self.BUTTON_EIGHT).click()
        self.driver.find_element(*self.BUTTON_EQUALS).click()

    def wait_for_result(self, expected_text: str) -> None:
        """Ожидает появление результата вычисления"""
        self.wait.until(
            EC.text_to_be_present_in_element(self.RESULT_FIELD, expected_text)
        )

    def get_result_text(self) -> str:
        """Возвращает результат вычисления"""
        result = self.wait.until(EC.visibility_of_element_located(self.RESULT_FIELD))
        return result.text.strip()
