"""Page Object for the SauceDemo inventory page."""

from collections.abc import Sequence

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Represent the product inventory and shopping cart navigation."""

    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    PRODUCT_BUTTONS = {
        "Sauce Labs Backpack": (
            By.ID,
            "add-to-cart-sauce-labs-backpack",
        ),
        "Sauce Labs Bolt T-Shirt": (
            By.ID,
            "add-to-cart-sauce-labs-bolt-t-shirt",
        ),
        "Sauce Labs Onesie": (
            By.ID,
            "add-to-cart-sauce-labs-onesie",
        ),
    }

    @allure.step("Добавить выбранные товары в корзину: {product_names}")
    def add_products(self, product_names: Sequence[str]) -> None:
        """Add each requested product to the shopping cart.

        :param product_names: Ordered sequence of supported product names.
        :return: None.
        """
        for product_name in product_names:
            self.click(self.PRODUCT_BUTTONS[product_name])

    @allure.step("Открыть корзину")
    def open_cart(self) -> None:
        """Open the shopping cart page.

        :return: None.
        """
        self.click(self.CART_LINK)
