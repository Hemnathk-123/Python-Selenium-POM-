"""
dashboard_page.py
-----------------
Page Object for the page shown AFTER a successful login (the dashboard / home).

Responsible for confirming a successful login and for performing LOGOUT.
Zen's logout is usually behind a profile/avatar menu, so the flow first opens
that menu and then clicks the logout option (with sensible fallbacks).
"""

from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Represents the post-login dashboard of the Zen Portal."""

    # ------------------------------------------------------------------ #
    # Locators
    # ------------------------------------------------------------------ #
    # An element that only exists once we are logged in (profile/avatar menu).
    PROFILE_MENU = (By.XPATH, "//*[contains(@class,'avatar') or contains(@class,'profile') or contains(@class,'user') or contains(@aria-label,'profile')]")
    # The logout control itself.
    LOGOUT_BUTTON = (By.XPATH, "//*[contains(translate(text(),'LOGOUT','logout'),'logout') or contains(translate(text(),'SIGN OUT','sign out'),'sign out') or contains(@href,'logout')]")

    def __init__(self, driver):
        super().__init__(driver)

    # ------------------------------------------------------------------ #
    # Actions
    # ------------------------------------------------------------------ #
    def is_loaded(self):
        """
        Return True if the dashboard has loaded after login.
        We confirm by checking the URL no longer contains 'login'.
        """
        return self.wait_for_url_contains_not_login()

    def wait_for_url_contains_not_login(self):
        """Wait until the URL changes away from the login page."""
        try:
            self.wait.until(lambda d: "login" not in d.current_url.lower())
            return True
        except TimeoutException:
            return False

    def open_profile_menu(self):
        """Open the profile/avatar dropdown that contains the logout option."""
        try:
            self.click(self.PROFILE_MENU)
        except TimeoutException:
            # Some layouts show logout directly without a menu - ignore.
            pass
        return self

    def logout(self):
        """
        Perform the full logout flow.

        Returns:
            bool: True if logout succeeded (back on login page), else False.
        """
        self.open_profile_menu()
        try:
            self.click(self.LOGOUT_BUTTON)
        except TimeoutException:
            raise TimeoutException("Logout button could not be located/clicked.")
        # After logout we expect to be redirected back to the login page.
        return self.wait_for_url_contains("login")
