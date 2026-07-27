from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


CALCULATOR_URL = (
    "https://bonigarcia.dev/selenium-webdriver-java/"
    "slow-calculator.html"
)


def calculator_button(text):
    return (
        By.XPATH,
        f"//span[normalize-space()='{text}']",
    )


def test_slow_calculator():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(CALCULATOR_URL)

        delay = wait.until(
            EC.visibility_of_element_located((By.ID, "delay"))
        )
        delay.clear()
        delay.send_keys("45")

        for button_text in ("7", "+", "8", "="):
            wait.until(
                EC.element_to_be_clickable(
                    calculator_button(button_text)
                )
            ).click()

        result = WebDriverWait(driver, 50).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, ".screen"),
                "15",
            )
        )

        assert result is True
        assert driver.find_element(
            By.CSS_SELECTOR,
            ".screen",
        ).text == "15"
    finally:
        driver.quit()
