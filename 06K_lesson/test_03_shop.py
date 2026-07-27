from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


SHOP_URL = "https://www.saucedemo.com/"

PRODUCT_BUTTON_IDS = (
    "add-to-cart-sauce-labs-backpack",
    "add-to-cart-sauce-labs-bolt-t-shirt",
    "add-to-cart-sauce-labs-onesie",
)


def test_shop_total():
    driver = webdriver.Firefox()
    wait = WebDriverWait(driver, 10)
    total_text = None

    try:
        driver.get(SHOP_URL)

        username = wait.until(
            EC.visibility_of_element_located(
                (By.ID, "user-name")
            )
        )
        password = driver.find_element(By.ID, "password")
        username.send_keys("standard_user")
        password.send_keys("secret_sauce")

        wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        ).click()

        for button_id in PRODUCT_BUTTON_IDS:
            wait.until(
                EC.element_to_be_clickable((By.ID, button_id))
            ).click()

        wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        ).click()

        wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()

        first_name = wait.until(
            EC.visibility_of_element_located(
                (By.ID, "first-name")
            )
        )
        first_name.send_keys("Katerina")
        driver.find_element(By.ID, "last-name").send_keys("Vaiman")
        driver.find_element(By.ID, "postal-code").send_keys("445000")

        wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        ).click()

        total_text = wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        ).text
    finally:
        driver.quit()

    assert total_text == "Total: $58.29"
