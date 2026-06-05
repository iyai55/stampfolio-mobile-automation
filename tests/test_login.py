import time

from pages.login_page import LoginPage


def test_login_successfully(driver):
    login_page = LoginPage(driver)
    login_page.login(
        "maroengsith@gmail.com",
        "Maroengsith@123"
    )
    time.sleep(5)
    driver.save_screenshot("home_screen.png")
    print(driver.page_source)
    assert login_page.is_home_screen_displayed()

def test_login_invalid_password(driver):
    login_page = LoginPage(driver)
    login_page.login(
        "maroengsith@gmail.com",
        "wfwefrwef"
    )
    time.sleep(5)
    driver.save_screenshot("invalid_Password.png")
    print(driver.page_source)
    assert login_page.invalid_password()

def test_login_less_6_char_password(driver):
    login_page = LoginPage(driver)
    login_page.login(
        "maroengsith@gmail.com",
        "1q2w"
    )
    time.sleep(5)
    driver.save_screenshot("less_than_6_Password.png")
    print(driver.page_source)
    assert login_page.less_6_char_password()

def test_login_empty_email(driver):
    login_page = LoginPage(driver)
    login_page.login(
        "",
        password="Maroengsith@123"
    )
    time.sleep(5)
    driver.save_screenshot("empty_email1.png")
    print(driver.page_source)
    assert login_page.login_empty_email()

def test_login_empty_password(driver):
    login_page = LoginPage(driver)
    login_page.login(
        "maroengsith@gmail.com",
        password=""
    )
    time.sleep(5)
    driver.save_screenshot("empty_password.png")
    print(driver.page_source)
    assert login_page.login_empty_password()

def test_logout_successfully(driver):
    login_page = LoginPage(driver)
    login_page.login(
        "maroengsith@gmail.com",
        password="Maroengsith@123"
    )
    time.sleep(5)
    driver.save_screenshot("home_before_logout.png")
    print(driver.page_source)
    login_page.logout_successfully()
    assert login_page.is_login_screen_displayed()