from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


FORM_URL = (
    "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
)

FORM_DATA = {
    "first-name": "Иван",
    "last-name": "Петров",
    "address": "Ленина, 55-3",
    "e-mail": "test@skypro.com",
    "phone": "+7985899998787",
    "city": "Москва",
    "country": "Россия",
    "job-position": "QA",
    "company": "SkyPro",
}


def has_css_class(locator, class_name):
    def condition(driver):
        classes = driver.find_element(*locator).get_attribute("class")
        return class_name in classes.split()

    return condition


def test_form_validation_colors():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(FORM_URL)

        for field_name, value in FORM_DATA.items():
            field = wait.until(
                EC.visibility_of_element_located(
                    (By.NAME, field_name)
                )
            )
            field.send_keys(value)

        submit_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[type='submit']")
            )
        )
        submit_button.click()

        zip_code = (By.ID, "zip-code")
        wait.until(has_css_class(zip_code, "alert-danger"))
        assert "alert-danger" in (
            driver.find_element(*zip_code)
            .get_attribute("class")
            .split()
        )

        for field_name in FORM_DATA:
            field_result = (By.ID, field_name)
            wait.until(
                has_css_class(field_result, "alert-success")
            )
            classes = (
                driver.find_element(*field_result)
                .get_attribute("class")
                .split()
            )
            assert "alert-success" in classes
    finally:
        driver.quit()
