import allure
from pages.LoginPage import LoginPage
from pages.main_shop_page import Main_shop
from pages.cart_page import CartPage
from pages.form_page import CheckoutPage


@allure.title("Проверка покупки трёх товаров в магазине Swag Labs")
@allure.description(
    "Тест авторизуется, добавляет в корзину рюкзак, "
    "футболку и слип, оформляет заказ с данными покупателя и проверяет, "
    "что итоговая сумма равна Total: $58.29."
)
@allure.feature("Магазин Swag Labs")
@allure.story("Покупка товаров в магазине")
@allure.severity(allure.severity_level.BLOCKER)
def test_shop(firefox_driver):
    login_page = LoginPage(firefox_driver)
    main_page = Main_shop(firefox_driver)
    cart_page = CartPage(firefox_driver)
    form_page = CheckoutPage(firefox_driver)

    with allure.step("Открыmь страницу авторизации сайта Swag Labs"):
        login_page.open_site()
    with allure.step(
        "Ввести в поля Username и Password данные, нажать на кнопку Login"
    ):
        login_page.login("standard_user", "secret_sauce")
    with allure.step("Добавить в корзину рюкзак Sauce Labs Backpack"):
        main_page.add_backpack_to_cart()
    with allure.step("Добавить в корзину футболку Sauce Labs Bolt T-Shirt"):
        main_page.add_bolt_tshirt_to_cart()
    with allure.step("Добавить в корзину слип Sauce Labs Onesie"):
        main_page.add_onesie_to_cart()
    with allure.step("Нажать на кнопку корзины"):
        main_page.open_cart()
    with allure.step("Перейти к оформлению заказа"):
        cart_page.click_checkout()
    with allure.step("Заполнить форму данными и нажать Continue"):
        form_page.fill_form("Anastasia", "Melnikova", "443106")
    with allure.step("Проверить итоговую сумму заказа"):
        total = form_page.get_total()
        assert total == "Total: $58.29", f"Итоговая сумма неверна: {total}"
