from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


DYNAMIC_LOADING_URL = (
    "https://the-internet.herokuapp.com/dynamic_loading/2"
)


def test_dynamic_loading(tmp_path):
    driver = webdriver.Chrome()

    try:
        driver.get(DYNAMIC_LOADING_URL)
        driver.find_element(By.CSS_SELECTOR, "#start button").click()

        result = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "#finish h4")
            )
        )

        screenshot = tmp_path / "dynamic_loading.png"
        assert driver.save_screenshot(str(screenshot))
        assert result.text == "Hello World!"
    finally:
        driver.quit()
