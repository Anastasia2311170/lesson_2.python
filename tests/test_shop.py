from pages.LoginPage import LoginPage
from pages.main_shop_page import Main_shop
from pages.cart_page import CartPage
from pages.form_page import CheckoutPage


def test_shop(firefox_driver):
    login_page = LoginPage(firefox_driver)
    main_page = Main_shop(firefox_driver)
    cart_page = CartPage(firefox_driver)
    form_page = CheckoutPage(firefox_driver)

    login_page.open_site()

    login_page.login("standard_user", "secret_sauce")

    main_page.add_backpack_to_cart()
    main_page.add_bolt_tshirt_to_cart()
    main_page.add_onesie_to_cart()

    main_page.open_cart()

    cart_page.click_checkout()

    form_page.fill_form("Anastasia", "Melnikova", "443106")

    total = form_page.get_total()

    assert total == "Total: $58.29", f"Итоговая сумма неверна: {total}"
