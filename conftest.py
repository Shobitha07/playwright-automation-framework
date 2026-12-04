import pytest
from playwright.sync_api import Playwright

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import API_BASE_URL, STANDARD_USER


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page).load()


@pytest.fixture
def logged_in_inventory(page, login_page) -> InventoryPage:
    """Logs in as the standard user and returns the inventory page."""
    login_page.login(**STANDARD_USER)
    # Wait for the inventory page to load before any test reads it.
    page.wait_for_url("**/inventory.html")
    return InventoryPage(page)


@pytest.fixture
def cart_page(page) -> CartPage:
    return CartPage(page)


@pytest.fixture(scope="session")
def api(playwright: Playwright):
    """Reusable API client, shared by all API tests."""
    context = playwright.request.new_context(
        base_url=API_BASE_URL,
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()