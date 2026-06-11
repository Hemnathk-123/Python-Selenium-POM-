"""
driver_factory.py
-----------------
A small factory class (OOP) responsible for creating and configuring the
Selenium WebDriver instance. Keeping driver creation in one place keeps the
rest of the framework clean and makes it trivial to switch browsers.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService

# webdriver-manager auto-downloads the matching ChromeDriver binary so the
# user does not need to manage driver versions manually.
from webdriver_manager.chrome import ChromeDriverManager

from config.config import Config


class DriverFactory:
    """Creates a ready-to-use WebDriver instance based on Config settings."""

    @staticmethod
    def get_driver():
        """
        Build and return a configured Chrome WebDriver.

        Returns:
            selenium.webdriver.Chrome: an initialised, maximised driver.
        """
        options = ChromeOptions()

        # Run headless in CI environments / when ZEN_HEADLESS=true.
        if Config.HEADLESS:
            options.add_argument("--headless=new")

        # Common stability flags (especially useful inside containers/CI).
        options.add_argument("--start-maximized")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        # Suppress noisy "DevTools listening" / password-manager popups.
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.add_experimental_option(
            "prefs",
            {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
            },
        )

        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        # Page-load timeout guards against pages that never finish loading.
        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        return driver
