from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_product_names(self):
        items = self.wait.until(
            EC.visibility_of_all_elements_located(self.CART_ITEM)
        )
        return [
            item.find_element(*self.ITEM_NAME).text
            for item in items
        ]

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
