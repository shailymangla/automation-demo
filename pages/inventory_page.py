from playwright.sync_api import Page
from pages.base_page import BasePage


class InventoryPage(BasePage):

    PRODUCT_TITLE = ".title"

    def verify_inventory_page(self):
        return self.page.locator(
            self.PRODUCT_TITLE
        ).inner_text() == "Products"

    def get_price_by_name(self, product_name: str):
        product = self.page.locator(
            ".inventory_item"
        ).filter(
            has_text=product_name
        )

        return product.locator(
            ".inventory_item_price"
        ).inner_text()

    def add_product_to_cart(self, product_name: str):
        product = self.page.locator(
            ".inventory_item"
        ).filter(
            has_text=product_name
        )

        product.locator(
            "button:has-text('Add to cart')"
        ).click()