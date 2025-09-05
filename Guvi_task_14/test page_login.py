from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    # Update these locators to match your Zen portal
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "loginBtn")
    ERROR = (By.XPATH, "//div[contains(text(),'Invalid')]")

    def enter_username(self, username):
        return self.type(*self.USERNAME, text=username)

    def enter_password(self, password):
        return self.type(*self.PASSWORD, text=password)

    def click_submit(self):
        return self.click(*self.SUBMIT)

    def is_error_visible(self):
        try:
            self.find(*self.ERROR)
            return True
        except:
            return False
