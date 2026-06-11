# Zen Portal Automation — Selenium + Pytest + Page Object Model (POM)

Automated UI test framework for the **GUVI Zen Portal** login/logout flow.
Built with **Python Selenium**, **Pytest**, the **Page Object Model**, **Explicit Waits**,
**Python OOP**, and **Selenium exception handling** — with an **HTML report**.

---

## 1. Project structure

```
zen_portal_automation/
├── config/
│   └── config.py            # URLs, credentials, timeouts (OOP Config class)
├── pages/                   # Page Object Model
│   ├── base_page.py         # BasePage: explicit waits + exception handling (parent class)
│   ├── login_page.py        # LoginPage: login screen actions/locators
│   └── dashboard_page.py    # DashboardPage: post-login + logout flow
├── tests/
│   ├── conftest.py          # Pytest fixtures (driver, login_page, creds skip)
│   └── test_zen_portal.py   # All positive & negative test cases
├── utils/
│   └── driver_factory.py    # DriverFactory: creates configured Chrome driver
├── reports/                 # Generated HTML reports land here
├── pytest.ini               # Pytest config + HTML report defaults + markers
├── requirements.txt
├── .env.example             # Template for credentials
└── README.md
```

---

## 2. Setup

```bash
# (recommended) create a virtual environment
python -m venv .venv
source .venv/bin/activate           # Windows: .venv\Scripts\activate

# install dependencies
pip install -r requirements.txt
```

`webdriver-manager` auto-downloads the correct ChromeDriver, so no manual driver setup is needed.

---

## 3. Configure credentials

The **positive** tests (successful login & logout) need valid Zen credentials.
Provide them in either of two ways:

**Option A — environment variables / `.env`** (recommended)

```bash
cp .env.example .env
# then edit .env and set ZEN_USERNAME and ZEN_PASSWORD
```

**Option B — edit `config/config.py`** and replace `YOUR_USERNAME` / `YOUR_PASSWORD`.

> If real credentials are NOT supplied, the positive tests **auto-skip** (so the
> suite still runs cleanly) while all the validation & negative tests still run.

---

## 4. Run the tests + generate the HTML report

```bash
# Run everything and produce the HTML report (reports/zen_report.html)
pytest

# Or be explicit:
pytest tests/test_zen_portal.py --html=reports/zen_report.html --self-contained-html -v

# Run only positive or only negative tests:
pytest -m positive
pytest -m negative
```

Open the report:

```
reports/zen_report.html
```

---

## 5. Test cases covered

| # | Test function                          | Type     | Requirement |
|---|----------------------------------------|----------|-------------|
| a | `test_successful_login`                | Positive | Successful Login |
| b | `test_unsuccessful_login`              | Negative | Unsuccessful Login |
| c | `test_validate_username_input_box`     | Positive | Validate Username input |
| c | `test_validate_password_input_box`     | Positive | Validate Password input |
| d | `test_validate_submit_button_working`  | Positive | Validate Submit button |
| d | `test_submit_with_empty_fields`        | Negative | Submit button (empty form) |
| e | `test_logout_functionality`            | Positive | Logout button functionality |

---

## 6. Requirements checklist

- ✅ Page Object Model (POM)
- ✅ Explicit Wait (`WebDriverWait` in `BasePage`)
- ✅ Pytest + HTML report (`pytest-html`)
- ✅ Positive **and** negative test cases
- ✅ Python OOP (classes + inheritance)
- ✅ Selenium exceptions handled (`TimeoutException`, `NoSuchElementException`, …)
- ✅ Proper function names + comments + clean structure
