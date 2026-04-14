from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    # Using team switcher display name as a stable indicator of authenticated state
    TEAM_SWITCHER_DISPLAY_NAME = (By.CSS_SELECTOR, ".hui-primaryteamswitcher__display-name span")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def is_loaded(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.TEAM_SWITCHER_DISPLAY_NAME)
        )
        return element.is_displayed() and element.text != ""