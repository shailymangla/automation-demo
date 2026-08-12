from playwright.sync_api import Page
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_LINK = ".shopping_cart_link"
    CART_ITEM = ".inventory_item_name"

    def open_cart(self):
        self.page.locator(
            self.CART_LINK
        ).click()

    def get_cart_item(self):
        return self.page.locator(
            self.CART_ITEM
        ).inner_text()