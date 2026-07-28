from selenium import webdriver

from pages.calculator_page import CalculatorPage


def test_slow_calculator():
    driver = webdriver.Chrome()

    try:
        calculator = CalculatorPage(driver)
        calculator.open()
        calculator.set_delay(45)
        calculator.click_buttons(("7", "+", "8", "="))

        result = calculator.wait_for_result("15", timeout=50)

        assert result == "15"
    finally:
        driver.quit()
