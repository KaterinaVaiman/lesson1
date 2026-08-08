"""Page Object for the SauceDemo checkout page."""

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Represent checkout customer data and order summary."""

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL = (By.CLASS_NAME, "summary_total_label")

    @allure.step("Заполнить данные покупателя")
    def fill_customer_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        """Fill in all customer information fields.

        :param first_name: Customer's first name.
        :param last_name: Customer's last name.
        :param postal_code: Customer's postal code.
        :return: None.
        """
        self.enter_text(self.FIRST_NAME_INPUT, first_name)
        self.enter_text(self.LAST_NAME_INPUT, last_name)
        self.enter_text(self.POSTAL_CODE_INPUT, postal_code)

    @allure.step("Продолжить оформление заказа")
    def continue_checkout(self) -> None:
        """Submit customer information and open the order summary.

        :return: None.
        """
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Получить итоговую сумму заказа")
    def get_total(self) -> str:
        """Return the total amount shown in the order summary.

        :return: Total label text as a string.
        """
        return self.get_text(self.TOTAL)
