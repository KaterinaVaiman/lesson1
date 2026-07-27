from urllib.parse import urlparse

from selenium import webdriver
from selenium.webdriver.common.by import By


BASE_URL = "https://httpbin.qa-territory.online/"
FORM_PATH = "/forms/post"


def test_navigation():
    driver = webdriver.Chrome()

    try:
        driver.get(BASE_URL)
        original_url = driver.current_url

        driver.find_element(By.LINK_TEXT, "HTML Form").click()
        assert urlparse(driver.current_url).path == FORM_PATH

        driver.back()
        assert driver.current_url == original_url
    finally:
        driver.quit()
