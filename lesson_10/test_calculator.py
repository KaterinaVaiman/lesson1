"""Allure-enabled UI test for the slow calculator."""

import allure
from selenium.webdriver.remote.webdriver import WebDriver

from pages.calculator_page import CalculatorPage


@allure.title("Сложение чисел в медленном калькуляторе")
@allure.description(
    "Проверка вычисления 7 + 8 после установленной задержки 45 секунд."
)
@allure.feature("Медленный калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_slow_calculator(chrome_driver: WebDriver) -> None:
    """Verify that the slow calculator returns 15 for 7 + 8."""
    calculator = CalculatorPage(chrome_driver)

    with allure.step("Открыть калькулятор"):
        calculator.open()

    with allure.step("Установить задержку результата 45 секунд"):
        calculator.set_delay(45)

    with allure.step("Выполнить вычисление 7 + 8"):
        calculator.click_buttons(("7", "+", "8", "="))

    with allure.step("Проверить результат вычисления"):
        result = calculator.wait_for_result("15", timeout=50)
        assert result == "15", "Калькулятор должен показать результат 15"
