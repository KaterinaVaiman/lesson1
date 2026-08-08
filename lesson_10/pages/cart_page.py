"""Page Object for the SauceDemo cart page."""

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    """Represent the shopping cart and its available actions."""

    CART_ITEM = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    @allure.step("Получить названия товаров в корзине")
    def get_product_names(self) -> list[str]:
        """Return names of all products currently displayed in the cart.

        :return: List of product names from visible cart items.
        """
        items = self.wait.until(
            EC.visibility_of_all_elements_located(self.CART_ITEM)
        )
        return [
            item.find_element(*self.ITEM_NAME).text
            for item in items
        ]

    @allure.step("Перейти к оформлению заказа")
    def checkout(self) -> None:
        """Click the checkout button.

        :return: None.
        """
        self.click(self.CHECKOUT_BUTTON)
