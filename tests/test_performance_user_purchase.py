from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.confirmation_page import ConfirmationPage


def test_performance_glitch_user_purchase_flow(page):
    # Initialize pages
    login_page = LoginPage(page)
    home_page = HomePage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    confirmation_page = ConfirmationPage(page)

    # Login
    login_page.login("performance_glitch_user", "secret_sauce")

    # Sort products Z → A and add products
    home_page.sort_products_z_to_a()
    home_page.product_add_after_sorting()
    assert home_page.get_cart_badge_count() == "2", "Cart should contain 2 items"

    # Open cart and remove item
    home_page.open_cart()
    checkout_page.remove_item()
    assert home_page.get_cart_badge_count() == "1", "Cart should contain 1 item"

    # Continue shopping and add more products
    cart_page.continue_shopping()
    home_page.add_products_to_cart()

    # Scroll (Playwright-style)
    page.mouse.wheel(0, 500)

    assert home_page.get_cart_badge_count() == "4", "Cart should contain 4 items"

    # Checkout
    home_page.open_cart()
    page.mouse.wheel(0, 500)
    cart_page.checkout()

    # Checkout information
    checkout_page.enter_details("Test", "User", "1212")
    assert checkout_page.get_item_total() == "Item total: $71.96", "Item total mismatch"

    # Finish purchase
    checkout_page.finish_checkout()
    assert confirmation_page.get_success_message() == "Thank you for your order!", \
        "Success message mismatch"

    # Back to products & logout
    confirmation_page.back_to_products()
    home_page.logout()

    assert login_page.get_login_button_value() == "Login", \
        "User should be logged out and see the Login button"
