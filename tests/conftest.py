"""
conftest.py
-----------
Shared Pytest fixtures.

- `driver`           : a fresh WebDriver per test, auto-closed afterwards.
- `login_page`       : a LoginPage already pointed at the Zen login URL.
- `requires_real_creds` : auto-skips POSITIVE tests when only placeholder
                          credentials are configured (keeps the suite green
                          out-of-the-box and clearly documents what to do).
"""

import pytest

from utils.driver_factory import DriverFactory
from pages.login_page import LoginPage
from config.config import Config


@pytest.fixture()
def driver():
    """Create a WebDriver before each test and quit it afterwards."""
    drv = DriverFactory.get_driver()
    yield drv
    # Teardown - always close the browser even if the test failed.
    drv.quit()


@pytest.fixture()
def login_page(driver):
    """Return a LoginPage with the Zen login page already loaded."""
    page = LoginPage(driver)
    page.load()
    return page


@pytest.fixture()
def requires_real_creds():
    """Skip a test if valid (non-placeholder) credentials are not set."""
    if Config.credentials_are_placeholders():
        pytest.skip(
            "Real Zen credentials not configured. "
            "Set ZEN_USERNAME / ZEN_PASSWORD env vars or edit config/config.py "
            "to run the positive (successful-login / logout) tests."
        )
