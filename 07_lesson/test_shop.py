from selenium import webdriver

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


PRODUCTS = (
    "Sauce Labs Backpack",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Onesie",
)


def test_shop_total():
    driver = webdriver.Firefox()

    try:
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_products(PRODUCTS)
        inventory_page.open_cart()

        assert set(cart_page.get_product_names()) == set(PRODUCTS)

        cart_page.checkout()
        checkout_page.fill_customer_information(
            first_name="Katerina",
            last_name="Vaiman",
            postal_code="445000",
        )
        checkout_page.continue_checkout()

        assert checkout_page.get_total() == "Total: $58.29"
    finally:
        driver.quit()
