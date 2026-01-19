class LoginPage:
    def __init__(self, page):
        self.page = page

        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_btn = page.locator("#login-button")
        self.error_msg = page.locator("//h3[@data-test='error']")

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_btn.click()

    def get_error_message(self):
        return self.error_msg.text_content()

    def get_login_button_value(self):
        return self.login_btn.get_attribute("value")
