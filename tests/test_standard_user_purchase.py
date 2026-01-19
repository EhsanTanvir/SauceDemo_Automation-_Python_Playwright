from playwright.sync_api._generated import Page
from pages import *
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.confirmation_page import ConfirmationPage
from pages.home_page import HomePage
from pages.login_page import LoginPage

def test_standard_user_purchase(page: Page):
    login = LoginPage(page)
    home = HomePage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)
    confirm = ConfirmationPage(page)

    login.login("standard_user", "secret_sauce")

    home.add_products_to_cart()
    assert home.get_cart_badge_count() == "3"

    home.open_cart()
    cart.checkout()

    checkout.enter_details("Test", "User", "1212")
    assert checkout.get_item_total() == "Item total: $55.97"

    checkout.finish_checkout()
    assert confirm.get_success_message() == "Thank you for your order!"
