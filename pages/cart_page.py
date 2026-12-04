from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = ".cart_item"
    ITEM_NAMES = ".inventory_item_name"

    def item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()
