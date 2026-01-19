class CartPage:
    def __init__(self, page):
        self.page = page
        self.checkout_btn = page.locator("[data-test='checkout']")
        self.continue_btn = page.locator("#continue-shopping")

    def checkout(self):
        self.checkout_btn.click()

    def continue_shopping(self):
        self.continue_btn.click()
