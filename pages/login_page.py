from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    LOGIN_URL = "https://www.hudl.com/login"

    EMAIL_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    LOGIN_ERROR = (By.ID, "error-element-password")
    EMAIL_ERROR = (By.ID, "error-cs-username-required")
    PASSWORD_ERROR = (By.ID, "error-cs-password-required")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        self.driver.get(self.LOGIN_URL)

    def enter_email(self, email):
        email_field = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )
        email_field.clear()
        email_field.send_keys(email)

    def enter_password(self, password):
        password_field = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        password_field.clear()
        password_field.send_keys(password)

    def click_continue(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        )
        button.click()

    def login(self, email, password):
        self.enter_email(email)
        self.click_continue()

        self.enter_password(password)
        self.click_continue()

    def get_current_url(self):
        return self.driver.current_url

    def is_login_error_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.LOGIN_ERROR)
        )    

    def is_email_error_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_ERROR)
        )    

    def is_password_error_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_ERROR)
        )