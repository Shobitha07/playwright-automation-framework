# Playwright Test Automation Framework (Python)

An end-to-end test automation framework that tests a demo web shop through the browser **and** a public REST API, using **Playwright**, **Python** and **Pytest**, with a **GitHub Actions** pipeline.

## What it covers
- **UI tests** against [SauceDemo](https://www.saucedemo.com): login (valid, invalid, locked-out), product listing, add/remove from cart.
- **API tests** against [JSONPlaceholder](https://jsonplaceholder.typicode.com): status codes, response bodies, creating data, negative cases.
- **Test types:** `smoke` and `regression` markers, so a quick suite can run before the full one.

## Design
- **Page Object Model** (`pages/`): locators and actions live in one place per page, so tests stay readable and a UI change means one fix.
- **Reusable fixtures** (`conftest.py`): shared login, page objects and an API client.
- **Config and test data** in `utils/config.py`, not inside tests.
- **Evidence on failure:** screenshots and Playwright traces are kept automatically, and an HTML report is generated.
- **CI/CD:** `.github/workflows/playwright.yml` runs smoke tests, then regression, on every push and pull request, and uploads the report as an artifact.

## Project structure
```
pages/          page objects (login, inventory, cart)
tests/ui/       browser tests
tests/api/      API tests
utils/          configuration and test data
conftest.py     fixtures
pytest.ini      markers and default options
```

## Run it locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                           # everything
pytest -m smoke                  # quick checks only
pytest -m api                    # API tests only
pytest --headed                  # watch the browser
```
Open `reports/report.html` for the results. To inspect a failure, run
`playwright show-trace test-results/<test-folder>/trace.zip`.

## Possible next steps
Checkout-flow tests, data-driven tests from a CSV file, cross-browser runs, and parallel execution with `pytest-xdist`.
![Playwright Tests]
(https://github.com/Shobitha07/playwright-automation-framework/actions/workflows/playwright.yml/badge.svg)
