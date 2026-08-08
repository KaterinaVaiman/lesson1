"""Page Object for the slow calculator demo."""

from collections.abc import Sequence

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage, Locator


class CalculatorPage(BasePage):
    """Represent the slow calculator page and its user actions."""

    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )
    DELAY_INPUT = (By.ID, "delay")
    RESULT_SCREEN = (By.CSS_SELECTOR, ".screen")

    @staticmethod
    def button(value: str) -> Locator:
        """Build a locator for a calculator button.

        :param value: Text displayed on the requested button.
        :return: Selenium XPath locator for the button.
        """
        return (
            By.XPATH,
            f"//span[normalize-space()='{value}']",
        )

    @allure.step("Открыть страницу медленного калькулятора")
    def open(self) -> None:
        """Open the slow calculator page.

        :return: None.
        """
        super().open(self.URL)

    @allure.step("Установить задержку калькулятора: {seconds} секунд")
    def set_delay(self, seconds: int) -> None:
        """Set the calculator result delay.

        :param seconds: Delay duration in seconds.
        :return: None.
        """
        self.enter_text(self.DELAY_INPUT, str(seconds))

    @allure.step("Нажать последовательность кнопок: {values}")
    def click_buttons(self, values: Sequence[str]) -> None:
        """Click calculator buttons in the specified order.

        :param values: Ordered sequence of button labels.
        :return: None.
        """
        for value in values:
            self.click(self.button(value))

    @allure.step("Дождаться результата {expected_result}")
    def wait_for_result(
        self,
        expected_result: str,
        timeout: int,
    ) -> str:
        """Wait for and return the expected calculator result.

        :param expected_result: Text expected on the result screen.
        :param timeout: Maximum wait duration in seconds.
        :return: Actual text displayed on the result screen.
        """
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(
                self.RESULT_SCREEN,
                expected_result,
            )
        )
        return self.get_text(self.RESULT_SCREEN)
