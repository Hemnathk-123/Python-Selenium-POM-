"""
login_page.py
-------------
Page Object for the Zen Portal LOGIN page.

It exposes high-level, business-readable actions (enter_username, login,
get_error_message ...) so test cases never deal with raw locators.
All low-level waiting/exception handling is inherited from BasePage.
"""

from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from config.config import Config


class LoginPage(BasePage):
    """Represents the Zen Portal login screen."""

    # ------------------------------------------------------------------ #
    # Locators (kept together for easy maintenance).
    # Multiple fallbacks are provided because Zen's markup can vary.
    # ------------------------------------------------------------------ #
    USERNAME_INPUT = (By.XPATH, "//input[@type='text' or @type='email' or @name='email' or contains(@placeholder,'mail')]")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' or @name='password' or contains(@placeholder,'assword')]")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' or contains(.,'Login') or contains(.,'Sign in') or contains(.,'Log in')]")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(@class,'error') or contains(@class,'invalid') or contains(@class,'alert') or contains(text(),'incorrect') or contains(text(),'Invalid')]")

    def __init__(self, driver):
        super().__init__(driver)

    # ------------------------------------------------------------------ #
    # Page-level actions
    # ------------------------------------------------------------------ #
    def load(self):
        """Open the Zen Portal login page."""
        self.open(Config.BASE_URL)
        return self

    def enter_username(self, username):
        """Type the username/email into the username box."""
        self.type_text(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        """Type the password into the password box."""
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_submit(self):
        """Click the login/submit button."""
        self.click(self.SUBMIT_BUTTON)
        return self

    def login(self, username, password):
        """Convenience method: full login flow in one call."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()
        return self

    # ------------------------------------------------------------------ #
    # Validation helpers used by the test cases
    # ------------------------------------------------------------------ #
    def is_username_input_displayed(self):
        """Return True if the username input box is visible."""
        return self.is_displayed(self.USERNAME_INPUT)

    def is_password_input_displayed(self):
        """Return True if the password input box is visible."""
        return self.is_displayed(self.PASSWORD_INPUT)

    def is_submit_button_enabled(self):
        """Return True if the submit button is enabled / clickable."""
        return self.is_enabled(self.SUBMIT_BUTTON)

    def get_password_value(self):
        """Return the current value typed in the password field."""
        return self.find_visible(self.PASSWORD_INPUT).get_attribute("value")

    def get_username_value(self):
        """Return the current value typed in the username field."""
        return self.find_visible(self.USERNAME_INPUT).get_attribute("value")

    def get_error_message(self):
        """
        Return the login error message text shown after a failed login,
        or an empty string if no error element appears.
        """
        try:
            return self.find_visible(self.ERROR_MESSAGE).text
        except TimeoutException:
            return ""

    def is_still_on_login_page(self):
        """Return True if the browser is still on the login URL."""
        return "login" in self.get_current_url().lower()
