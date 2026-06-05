
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def enter_email(self, email):
        fields = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.EditText")
        fields[0].click()
        fields[0].send_keys(email)
        print("Email after input:", fields[0].get_attribute("text"))

    def enter_password(self, password):
        fields = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.EditText")
        fields[1].click()
        fields[1].send_keys(password)
        print("Password after input:", fields[1].get_attribute("text"))

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_sign_in()

    def is_home_screen_displayed(self):
        element = self.driver.find_element(AppiumBy.XPATH,  '//android.view.View[@content-desc="My Stamps"]')
        return element.is_displayed()

    def get_email_text(self):
        fields = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.EditText")
        return fields[0].text

    def get_password_text(self):
        fields = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.EditText")
        return fields[1].text

    def click_sign_in(self):
        sign_in_button = self.driver.find_element(
            AppiumBy.XPATH,'//android.widget.Button[@content-desc="Sign In"]'
        )
        sign_in_button.click()

    def invalid_password(self):
        invalid_pass = self.driver.find_element(
            AppiumBy.XPATH, '//android.view.View[@content-desc="Invalid email or password."]'
        )
        return invalid_pass.is_displayed()

    def less_6_char_password(self):
        less_6 = self.driver.find_element(
            AppiumBy.XPATH, '//android.view.View[@content-desc="Password must be at least 6 characters"]'
        )
        return less_6.is_displayed()

    def login_empty_email(self):
        empty_email = self.driver.find_element(
            AppiumBy.XPATH, '//*[contains(@content-desc,"Please enter your email")]')
        return empty_email.is_displayed()

    def login_empty_password(self):
        empty_email = self.driver.find_element(
            AppiumBy.XPATH, '//*[contains(@content-desc,"Please enter a password")]')
        return empty_email.is_displayed()

    def click_menu(self):
        menu = self.driver.find_element(
            AppiumBy.ACCESSIBILITY_ID, 'Menu'
        )
        menu.click()

    def click_log_out(self):
        sign_out_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH, '//*[contains(@content-desc,"Sign Out")]')
            )
        )
        sign_out_button.click()

    def logout_successfully(self):
        # กด 3 ขีด
        self.click_menu()
        self.driver.save_screenshot("menu_open.png")
        print(self.driver.page_source)
        self.click_log_out()

    def is_login_screen_displayed(self):
        sign_in = self.driver.find_element(
            AppiumBy.XPATH, '//*[contains(@content-desc,"Sign In")]'
        )
        return sign_in.is_displayed()


