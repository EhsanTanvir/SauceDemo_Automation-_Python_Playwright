from playwright.sync_api import Selectors

class HomePage:
    def __init__(self, page):
        self.page = page

        self.burger_menu = page.locator("#react-burger-menu-btn")
        self.reset_link = page.locator("#reset_sidebar_link")
        self.close_menu = page.locator("#react-burger-cross-btn")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator(".shopping_cart_link")
        self.logout_link = page.locator("#logout_sidebar_link")
        self.sort_dropdown = page.locator(".product_sort_container")

        self.backpack = page.locator("#add-to-cart-sauce-labs-backpack")
        self.bike_light = page.locator("#add-to-cart-sauce-labs-bike-light")
        self.tshirt = page.locator("#add-to-cart-sauce-labs-bolt-t-shirt")
        self.red_tshirt = page.locator("id=add-to-cart-test.allthethings()-t-shirt-(red)")
        self.fleece = page.locator("#add-to-cart-sauce-labs-fleece-jacket")

    def sort_products_z_to_a(self):
        self.sort_dropdown.select_option("za")

    def add_products_to_cart(self):
        self.backpack.click()
        self.bike_light.click()
        self.tshirt.click()

    def product_add_after_sorting(self):
        self.red_tshirt.click()
        self.fleece.click()

    def get_cart_badge_count(self):
        return self.cart_badge.text_content()

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.burger_menu.click()
        self.logout_link.click()
