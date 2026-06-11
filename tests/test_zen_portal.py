"""
test_zen_portal.py
------------------
Pytest test-suite for the Zen Portal covering the required scenarios:

    a) Successful Login            -> test_successful_login        (POSITIVE)
    b) Unsuccessful Login          -> test_unsuccessful_login      (NEGATIVE)
    c) Validate Username/Password  -> test_validate_username_input_box
                                      test_validate_password_input_box
    d) Validate Submit button      -> test_validate_submit_button_working
    e) Validate Logout button      -> test_logout_functionality    (POSITIVE)

The framework uses:
    * Page Object Model  (LoginPage / DashboardPage / BasePage)
    * Explicit Waits     (WebDriverWait inside BasePage)
    * Python OOP         (classes + inheritance)
    * Selenium exception handling (TimeoutException, etc.)

Run with HTML report:
    pytest tests/test_zen_portal.py --html=reports/zen_report.html --self-contained-html -v
"""

import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.config import Config


# ====================================================================== #
#  a) POSITIVE - Successful Login
# ====================================================================== #
@pytest.mark.positive
def test_successful_login(login_page, requires_real_creds):
    """A valid username + password should log the user in (leave login page)."""
    login_page.login(Config.USERNAME, Config.PASSWORD)

    dashboard = DashboardPage(login_page.driver)
    assert dashboard.is_loaded(), (
        "Expected to be redirected away from the login page after a valid login."
    )


# ====================================================================== #
#  b) NEGATIVE - Unsuccessful Login
# ====================================================================== #
@pytest.mark.negative
def test_unsuccessful_login(login_page):
    """Invalid credentials must NOT log in - user stays on the login page."""
    login_page.login(Config.INVALID_USERNAME, Config.INVALID_PASSWORD)

    # The user must remain on the login page (no redirect to dashboard).
    assert login_page.is_still_on_login_page(), (
        "Login unexpectedly succeeded with invalid credentials."
    )


# ====================================================================== #
#  c) Validate the Username input box
# ====================================================================== #
@pytest.mark.positive
def test_validate_username_input_box(login_page):
    """The username input must be visible and accept typed text."""
    assert login_page.is_username_input_displayed(), "Username box is not displayed."

    sample = "sample_user@example.com"
    login_page.enter_username(sample)
    assert login_page.get_username_value() == sample, (
        "Username field did not retain the entered text."
    )


# ====================================================================== #
#  c) Validate the Password input box
# ====================================================================== #
@pytest.mark.positive
def test_validate_password_input_box(login_page):
    """The password input must be visible, masked and accept typed text."""
    assert login_page.is_password_input_displayed(), "Password box is not displayed."

    sample = "SecretPass123"
    login_page.enter_password(sample)
    assert login_page.get_password_value() == sample, (
        "Password field did not retain the entered text."
    )


# ====================================================================== #
#  d) Validate the Submit button
# ====================================================================== #
@pytest.mark.positive
def test_validate_submit_button_working(login_page):
    """The submit button must be present and enabled (clickable)."""
    assert login_page.is_submit_button_enabled(), (
        "Submit/Login button is not enabled or not present."
    )


# ====================================================================== #
#  d-extra) NEGATIVE - Submitting empty form keeps user on login page
# ====================================================================== #
@pytest.mark.negative
def test_submit_with_empty_fields(login_page):
    """Clicking submit with empty fields should NOT log the user in."""
    login_page.click_submit()
    assert login_page.is_still_on_login_page(), (
        "Empty-field submission unexpectedly left the login page."
    )


# ====================================================================== #
#  e) POSITIVE - Validate Logout functionality
# ====================================================================== #
@pytest.mark.positive
def test_logout_functionality(login_page, requires_real_creds):
    """After a valid login, the logout button must return the user to login."""
    # First, log in with valid credentials.
    login_page.login(Config.USERNAME, Config.PASSWORD)

    dashboard = DashboardPage(login_page.driver)
    assert dashboard.is_loaded(), "Pre-condition failed: could not log in to test logout."

    # Now perform logout and verify we land back on the login page.
    logged_out = dashboard.logout()
    assert logged_out, "Logout did not return the user to the login page."
