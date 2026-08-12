from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_add_bolt_tshirt_to_cart(page):

    # Open website
    page.goto("https://www.saucedemo.com/")

    # Create page objects
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    # Login
    login.login(
        "standard_user",
        "secret_sauce"
    )

    # Verify Products page
    assert inventory.verify_inventory_page()

    # Product name
    product_name = "Sauce Labs Bolt T-Shirt"

    # Get price
    price = inventory.get_price_by_name(
        product_name
    )

    print("Product:", product_name)
    print("Price:", price)

    # Add Bolt T-Shirt to cart
    inventory.add_product_to_cart(
        product_name
    )

    # Open cart
    cart.open_cart()

    # Verify product in cart
    cart_product = cart.get_cart_item()

    assert cart_product == product_name