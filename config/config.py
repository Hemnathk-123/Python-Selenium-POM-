"""
config.py
---------
Central configuration for the Zen Portal automation framework.

Credentials are read from environment variables (or a .env file) when present,
otherwise the placeholder values below are used. Replace the placeholders with
your own valid Zen Portal credentials before running the POSITIVE test cases,
OR export them as environment variables:

    export ZEN_USERNAME="your_email@example.com"
    export ZEN_PASSWORD="your_password"
"""

import os

# Optional: load variables from a .env file if python-dotenv is installed.
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    # python-dotenv is optional; environment variables still work without it.
    pass


class Config:
    """Holds all configurable constants used across the framework (OOP style)."""

    # ------------------------------------------------------------------ #
    # Application Under Test
    # ------------------------------------------------------------------ #
    BASE_URL = os.getenv("ZEN_BASE_URL", "https://www.zenclass.in/login")

    # ------------------------------------------------------------------ #
    # Credentials (replace the placeholders or use environment variables)
    # ------------------------------------------------------------------ #
    USERNAME = os.getenv("ZEN_USERNAME", "YOUR_USERNAME")          # e.g. you@example.com
    PASSWORD = os.getenv("ZEN_PASSWORD", "YOUR_PASSWORD")          # your valid password

    # A set of credentials that are guaranteed to be wrong (negative tests)
    INVALID_USERNAME = "invalid_user@notreal.com"
    INVALID_PASSWORD = "WrongPassword123!"

    # ------------------------------------------------------------------ #
    # Timeouts (seconds) used by Explicit Waits
    # ------------------------------------------------------------------ #
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 30

    # ------------------------------------------------------------------ #
    # Browser settings
    # ------------------------------------------------------------------ #
    BROWSER = os.getenv("ZEN_BROWSER", "chrome").lower()
    HEADLESS = os.getenv("ZEN_HEADLESS", "false").lower() == "true"

    @classmethod
    def credentials_are_placeholders(cls) -> bool:
        """Return True if real credentials have NOT been supplied yet."""
        return cls.USERNAME == "YOUR_USERNAME" or cls.PASSWORD == "YOUR_PASSWORD"
