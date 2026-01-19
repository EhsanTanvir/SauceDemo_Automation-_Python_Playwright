class ConfirmationPage:
    def __init__(self, page):
        self.page = page
        self.success_msg = page.locator("[data-test='complete-header']")
        self.back_btn = page.locator("#back-to-products")

    def get_success_message(self):
        return self.success_msg.text_content()

    def back_to_products(self):
        self.back_btn.click()
