from pages.login_page import LoginPage

def test_locked_out_user(page):
    login = LoginPage(page)
    assert page.title() == "Swag Labs"

    login.login("locked_out_user", "secret_sauce")
    assert login.get_error_message() == \
        "Epic sadface: Sorry, this user has been locked out."
