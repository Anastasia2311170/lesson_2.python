from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    USER_NAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_site(self):
        self.driver.get("https://www.saucedemo.com/")

    def login(self, user_name, password):
        input_user_name = self.wait.until(
            EC.presence_of_element_located(self.USER_NAME)
        )
        input_user_name.send_keys(user_name)

        input_password = self.wait.until(
            EC.presence_of_element_located(self.PASSWORD))
        input_password.send_keys(password)

        click_login = self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON))
        click_login.click()
