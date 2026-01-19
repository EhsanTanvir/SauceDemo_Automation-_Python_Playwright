class CheckoutPage:
    def __init__(self, page):
        self.page = page

        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_btn = page.locator("#continue")
        self.item_total = page.locator("[data-test='subtotal-label']")
        self.finish_btn = page.locator("#finish")
        self.remove_red_shirt = page.locator("#remove-sauce-labs-fleece-jacket")

    def enter_details(self, first, last, zip_code):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(zip_code)
        self.continue_btn.click()

    def get_item_total(self):
        return self.item_total.text_content()

    def remove_item(self):
        self.remove_red_shirt.click()

    def finish_checkout(self):
        self.finish_btn.click()
