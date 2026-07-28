from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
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

    def add_products(self, product_names):
        for product_name in product_names:
            self.click(self.PRODUCT_BUTTONS[product_name])

    def open_cart(self):
        self.click(self.CART_LINK)
