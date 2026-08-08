"""Base Page Object with reusable Selenium interactions."""

import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class BasePage:
    """Provide common browser operations for all Page Objects."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        """Initialize a page object.

        :param driver: Selenium WebDriver controlling the browser.
        :param timeout: Maximum explicit-wait duration in seconds.
        :return: None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Открыть страницу {url}")
    def open(self, url: str) -> None:
        """Open the specified URL in the current browser window.

        :param url: Absolute address of the page to open.
        :return: None.
        """
        self.driver.get(url)

    @allure.step("Нажать на элемент")
    def click(self, locator: Locator) -> None:
        """Wait until an element is clickable and click it.

        :param locator: Selenium locator in ``(strategy, value)`` form.
        :return: None.
        """
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Ввести текст «{value}»")
    def enter_text(
        self,
        locator: Locator,
        value: str,
        clear: bool = True,
    ) -> None:
        """Wait for an input and enter text into it.

        :param locator: Selenium locator in ``(strategy, value)`` form.
        :param value: Text to enter.
        :param clear: Whether to clear the input before typing.
        :return: None.
        """
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        if clear:
            element.clear()
        element.send_keys(value)

    @allure.step("Получить текст элемента")
    def get_text(self, locator: Locator) -> str:
        """Return the visible text of an element.

        :param locator: Selenium locator in ``(strategy, value)`` form.
        :return: Visible element text as a string.
        """
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text
