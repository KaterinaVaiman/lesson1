"""Page Object for the SauceDemo login page."""

import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Represent the SauceDemo authentication page."""

    URL = "https://www.saucedemo.com/"
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    @allure.step("Открыть страницу авторизации SauceDemo")
    def open(self) -> None:
        """Open the SauceDemo login page.

        :return: None.
        """
        super().open(self.URL)

    @allure.step("Авторизоваться пользователем {username}")
    def login(self, username: str, password: str) -> None:
        """Enter credentials and submit the login form.

        :param username: SauceDemo account name.
        :param password: SauceDemo account password.
        :return: None.
        """
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
