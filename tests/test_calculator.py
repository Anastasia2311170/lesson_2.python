from pages.calculator_page import CalculatorPage


def test_result_text(driver):
    page = CalculatorPage(driver)
    page.open_calculator()
    page.set_delay()
    page.click_button()

    page.wait_for_result("15")
    assert page.get_result_text() == "15", "Результат вычисления неверный"
