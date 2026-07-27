import json
import os

from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


GITFLIC_URL = "https://gitflic.ru/"


def get_required_setting(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Environment variable {name} is required")
    return value


def get_cookies(name):
    cookies = json.loads(get_required_setting(name))
    if isinstance(cookies, dict):
        cookies = [cookies]

    if not isinstance(cookies, list) or not cookies:
        raise ValueError(f"{name} must contain a cookie or cookie list")

    return cookies


def add_cookies(driver, cookies):
    for cookie in cookies:
        driver.add_cookie(cookie)
        saved_cookie = driver.get_cookie(cookie["name"])
        assert saved_cookie is not None
        assert saved_cookie["value"] == cookie["value"]


def open_profile(driver, profile_url):
    driver.refresh()
    driver.get(profile_url)
    WebDriverWait(driver, 10).until(EC.url_contains(profile_url))
    return driver.current_url


def test_session_storage_auth():
    user_1_cookies = get_cookies("GITFLIC_USER_1_COOKIES")
    user_2_cookies = get_cookies("GITFLIC_USER_2_COOKIES")
    user_1_profile = get_required_setting("GITFLIC_USER_1_PROFILE")
    user_2_profile = get_required_setting("GITFLIC_USER_2_PROFILE")

    driver = webdriver.Chrome()

    try:
        driver.get(GITFLIC_URL)
        add_cookies(driver, user_1_cookies)
        user_1_url = open_profile(driver, user_1_profile)

        driver.delete_all_cookies()
        driver.get(GITFLIC_URL)
        add_cookies(driver, user_2_cookies)
        user_2_url = open_profile(driver, user_2_profile)

        assert user_1_url != user_2_url
    finally:
        driver.quit()
