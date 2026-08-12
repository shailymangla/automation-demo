from playwright.sync_api import Page


def test_playwright_demo(page: Page):
    page.goto("https://www.saucedemo.com/")

    assert "Swag Labs" in page.title()