"""
base_page.py
------------
BasePage is the parent of every Page Object (OOP inheritance).

It wraps Selenium's WebDriverWait so that EVERY interaction uses an
Explicit Wait (mandatory requirement), and it centralises Selenium
exception handling so individual pages stay clean and readable.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementNotInteractableException,
    StaleElementReferenceException,
)

from config.config import Config


class BasePage:
    """Common Selenium actions shared by all page objects."""

    def __init__(self, driver):
        """
        Args:
            driver: an active Selenium WebDriver instance.
        """
        self.driver = driver
        # One reusable explicit-wait object for the whole page lifetime.
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    # ------------------------------------------------------------------ #
    # Navigation
    # ------------------------------------------------------------------ #
    def open(self, url):
        """Navigate the browser to the given URL."""
        self.driver.get(url)

    def get_title(self):
        """Return the current page title."""
        return self.driver.title

    def get_current_url(self):
        """Return the current browser URL."""
        return self.driver.current_url

    # ------------------------------------------------------------------ #
    # Explicit-wait based element helpers (with exception handling)
    # ------------------------------------------------------------------ #
    def find_visible(self, locator):
        """
        Wait until an element is VISIBLE and return it.

        Raises:
            TimeoutException: if the element never becomes visible.
        """
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(
                f"Element not visible within {Config.EXPLICIT_WAIT}s: {locator}"
            )

    def find_clickable(self, locator):
        """
        Wait until an element is CLICKABLE and return it.

        Raises:
            TimeoutException: if the element never becomes clickable.
        """
        try:
            return self.wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            raise TimeoutException(
                f"Element not clickable within {Config.EXPLICIT_WAIT}s: {locator}"
            )

    def type_text(self, locator, text):
        """Clear a field (waited) and type the supplied text into it."""
        try:
            element = self.find_visible(locator)
            element.clear()
            element.send_keys(text)
        except (ElementNotInteractableException, StaleElementReferenceException) as exc:
            # Re-raise with a clearer message for the report.
            raise ElementNotInteractableException(
                f"Could not type into element {locator}: {exc}"
            )

    def click(self, locator):
        """Wait for an element to be clickable, then click it."""
        self.find_clickable(locator).click()

    # ------------------------------------------------------------------ #
    # State checks
    # ------------------------------------------------------------------ #
    def is_displayed(self, locator):
        """
        Return True if the element is present & visible, False otherwise.
        Never raises - useful for boolean assertions in negative tests.
        """
        try:
            return self.find_visible(locator).is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def is_enabled(self, locator):
        """Return True if the element is enabled (e.g. a submit button)."""
        try:
            return self.find_visible(locator).is_enabled()
        except (TimeoutException, NoSuchElementException):
            return False

    def wait_for_url_contains(self, fragment):
        """Wait until the current URL contains the given fragment."""
        try:
            return self.wait.until(EC.url_contains(fragment))
        except TimeoutException:
            return False
