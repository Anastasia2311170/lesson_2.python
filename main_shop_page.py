from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Main_shop:
    """ "Этот класс представляет страницу с товарами"""

    BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    T_SHIRT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    ONESIE = (By.ID, "add-to-cart-sauce-labs-onesie")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver) -> None:
        """Инициализирует объект страницы"""
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def add_backpack_to_cart(self) -> None:
        """Ждет пока у товара кнопка добавления станет кликабельной и добавляет в корзину рюкзак Sauce Labs Backpack"""
        self.wait.until(EC.element_to_be_clickable(self.BACKPACK)).click()

    def add_bolt_tshirt_to_cart(self) -> None:
        """Ждет пока у товара кнопка добавления станет кликабельной и добавляет в корзину футболку Sauce Labs Bolt T-Shirt"""
        self.wait.until(EC.element_to_be_clickable(self.T_SHIRT)).click()

    def add_onesie_to_cart(self) -> None:
        """Ждет пока у товара кнопка добавления станет кликабельной и добавляет в корзину слип Sauce Labs Onesie"""
        self.wait.until(EC.element_to_be_clickable(self.ONESIE)).click()

    def open_cart(self) -> None:
        """Ждет пока кнопка корзины станет кликабельной и нажимает на нее"""
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
