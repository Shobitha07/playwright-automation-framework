from pages.base_page import BasePage


class InventoryPage(BasePage):
    ITEMS = ".inventory_item"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"

    def add_to_cart(self, product_slug: str):
        self.page.click(f'[data-test="add-to-cart-{product_slug}"]')
        # Wait until the page confirms the add (button flips to "Remove").
        self.page.locator(f'[data-test="remove-{product_slug}"]').wait_for()

    def remove_from_cart(self, product_slug: str):
        self.page.click(f'[data-test="remove-{product_slug}"]')
        self.page.locator(f'[data-test="add-to-cart-{product_slug}"]').wait_for()

    def item_count(self) -> int:
        # Wait for the first product to render; count() alone does not wait.
        self.page.locator(self.ITEMS).first.wait_for()
        return self.page.locator(self.ITEMS).count()

    def cart_badge_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        return int(badge.inner_text()) if badge.count() else 0

    def open_cart(self):
        self.page.click(self.CART_LINK)
        # Wait for the cart page to finish loading before the test reads it.
        self.page.wait_for_url("**/cart.html")