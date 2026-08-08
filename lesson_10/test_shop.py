"""Allure-enabled UI test for the SauceDemo purchase flow."""

import allure
from selenium.webdriver.remote.webdriver import WebDriver

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PRODUCTS = (
    "Sauce Labs Backpack",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Onesie",
)


@allure.title("Оформление заказа с тремя товарами")
@allure.description(
    "Проверка состава корзины и итоговой суммы заказа в SauceDemo."
)
@allure.feature("Интернет-магазин SauceDemo")
@allure.severity(allure.severity_level.BLOCKER)
def test_shop_total(firefox_driver: WebDriver) -> None:
    """Verify selected products and the final SauceDemo order total."""
    login_page = LoginPage(firefox_driver)
    inventory_page = InventoryPage(firefox_driver)
    cart_page = CartPage(firefox_driver)
    checkout_page = CheckoutPage(firefox_driver)

    with allure.step("Авторизоваться в SauceDemo"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить три товара и открыть корзину"):
        inventory_page.add_products(PRODUCTS)
        inventory_page.open_cart()

    with allure.step("Проверить состав корзины"):
        actual_products = cart_page.get_product_names()
        assert set(actual_products) == set(PRODUCTS), (
            "В корзине должны находиться три выбранных товара"
        )

    with allure.step("Перейти к оформлению заказа"):
        cart_page.checkout()
        checkout_page.fill_customer_information(
            first_name="Katerina",
            last_name="Vaiman",
            postal_code="445000",
        )
        checkout_page.continue_checkout()

    with allure.step("Проверить итоговую сумму заказа"):
        actual_total = checkout_page.get_total()
        assert actual_total == "Total: $58.29", (
            "Итоговая сумма заказа должна быть Total: $58.29"
        )
