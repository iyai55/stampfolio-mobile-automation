import time

from pages.login_page import LoginPage


def test_login_successfully(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "maroengsith@gmail.com",
        "Maroengsith@123"
    )

    time.sleep(5)

    # assert login_page.get_email_text() == "maroengsith@gmail.com"
    # assert len(login_page.get_password_text()) > 0
    driver.save_screenshot("home_screen.png")
    print(driver.page_source)
    assert login_page.is_home_screen_displayed()
