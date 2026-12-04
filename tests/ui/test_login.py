import pytest

from utils.config import LOCKED_USER, STANDARD_USER


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login_shows_products(login_page, page):
    login_page.login(**STANDARD_USER)
    assert page.url.endswith("/inventory.html")
    assert login_page.title_text() == "Products"


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_invalid_login_shows_error(login_page, username, password, expected_error):
    login_page.login(username, password)
    assert expected_error in login_page.error_message()


@pytest.mark.ui
@pytest.mark.regression
def test_locked_out_user_cannot_login(login_page):
    login_page.login(**LOCKED_USER)
    assert "locked out" in login_page.error_message()
