from playwright.sync_api import expect

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = ".cart_item"
    ITEM_NAMES = ".inventory_item_name"

    def expect_item_count(self, expected: int):
        """Retries automatically until the cart shows the expected number of items."""
        expect(self.page.locator(self.CART_ITEMS)).to_have_count(expected)

    def item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()