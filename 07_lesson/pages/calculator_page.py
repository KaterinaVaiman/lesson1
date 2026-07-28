from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class CalculatorPage(BasePage):
    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )
    DELAY_INPUT = (By.ID, "delay")
    RESULT_SCREEN = (By.CSS_SELECTOR, ".screen")

    @staticmethod
    def button(value):
        return (
            By.XPATH,
            f"//span[normalize-space()='{value}']",
        )

    def open(self):
        super().open(self.URL)

    def set_delay(self, seconds):
        self.enter_text(self.DELAY_INPUT, str(seconds))

    def click_buttons(self, values):
        for value in values:
            self.click(self.button(value))

    def wait_for_result(self, expected_result, timeout):
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(
                self.RESULT_SCREEN,
                expected_result,
            )
        )
        return self.get_text(self.RESULT_SCREEN)
