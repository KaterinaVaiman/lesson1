"""Pytest fixtures for browser creation and guaranteed cleanup."""

import os
from collections.abc import Iterator

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver


def _headless_mode_enabled() -> bool:
    """Return whether browsers should run without a visible window.

    :return: ``True`` when ``HEADLESS`` contains a supported true value.
    """
    value = os.getenv("HEADLESS", "false").strip().lower()
    return value in {"1", "true", "yes", "on"}


@pytest.fixture
def chrome_driver() -> Iterator[WebDriver]:
    """Create a Chrome WebDriver and close it after the test.

    :return: Iterator yielding a configured Chrome WebDriver.
    """
    options = ChromeOptions()
    if _headless_mode_enabled():
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def firefox_driver() -> Iterator[WebDriver]:
    """Create a Firefox WebDriver and close it after the test.

    :return: Iterator yielding a configured Firefox WebDriver.
    """
    options = FirefoxOptions()
    if _headless_mode_enabled():
        options.add_argument("-headless")

    driver = webdriver.Firefox(options=options)
    driver.set_window_size(1920, 1080)
    yield driver
    driver.quit()
