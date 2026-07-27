from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


FORM_URL = "https://httpbin.qa-territory.online/forms/post"


def test_form_submission():
    driver = webdriver.Chrome()

    try:
        driver.get(FORM_URL)
        original_url = driver.current_url

        driver.find_element(By.NAME, "custname").send_keys("Katerina")
        driver.find_element(
            By.XPATH,
            "//button[contains(normalize-space(), 'Submit')]",
        ).click()

        WebDriverWait(driver, 10).until(EC.url_changes(original_url))
        assert driver.current_url != original_url
    finally:
        driver.quit()
