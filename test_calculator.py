import allure
from pages.calculator_page import CalculatorPage


@allure.title("Проверка результата вычисления 7 + 8 на медленном калькуляторе")
@allure.description(
    "Тест открывает страницу медленного калькулятора, устанавливает"
    "задержку вычисления 45 секунд, вычисляет 7 + 8 и проверяет, "
    "что на экране появился результат 15."
)
@allure.feature("Медленный калькулятор")
@allure.story("Результат вычисления медленного калькулятора")
@allure.severity(allure.severity_level.BLOCKER)
def test_result_text(driver):
    with allure.step("Открыть страницу калькулятора"):
        page = CalculatorPage(driver)
        page.open_calculator()
    with allure.step("Установить в поле задержки значение 45"):
        page.set_delay()
    with allure.step("Нажать кнопки калькулятора для вычисления 7+8 ="):
        page.click_button()
    with allure.step("Ожидать появление результата вычисления"):
        page.wait_for_result("15")
    with allure.step("Проверить результат вычисления"):
        assert page.get_result_text() == "15", "Результат вычисления неверный"
