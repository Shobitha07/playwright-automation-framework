import pytest

from utils.config import BACKPACK, BIKE_LIGHT


@pytest.mark.ui
@pytest.mark.smoke
def test_inventory_lists_products(logged_in_inventory):
    assert logged_in_inventory.item_count() == 6


@pytest.mark.ui
@pytest.mark.smoke
def test_add_item_updates_cart_badge(logged_in_inventory):
    logged_in_inventory.add_to_cart(BACKPACK)
    assert logged_in_inventory.cart_badge_count() == 1


@pytest.mark.ui
@pytest.mark.regression
def test_cart_shows_added_items(logged_in_inventory, cart_page):
    logged_in_inventory.add_to_cart(BACKPACK)
    logged_in_inventory.add_to_cart(BIKE_LIGHT)
    logged_in_inventory.open_cart()
    assert cart_page.item_count() == 2
    assert "Sauce Labs Backpack" in cart_page.item_names()


@pytest.mark.ui
@pytest.mark.regression
def test_remove_item_clears_cart_badge(logged_in_inventory):
    logged_in_inventory.add_to_cart(BACKPACK)
    logged_in_inventory.remove_from_cart(BACKPACK)
    assert logged_in_inventory.cart_badge_count() == 0
