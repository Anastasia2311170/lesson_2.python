from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    CHECKOUT_BUTTON = (By.ID, "checkout")
    ITEM_NAME = (
        By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(
            self.CHECKOUT_BUTTON)).click()

    def check_items_in_cart(self):
        items = self.wait.until(
            EC.presence_of_all_elements_located(self.ITEM_NAME))
        return [item.text for item in items]
