from selenium.webdriver.common.by import By
from .base_page import BasePage


class DashboardPage(BasePage):
    # Update these locators to match your Zen portal
    DASHBOARD = (By.ID, "dashboard")
    LOGOUT = (By.ID, "logoutBtn")

    def is_dashboard_visible(self):
        self.find(*self.DASHBOARD)
        return True

    def logout(self):
        return self.click(*self.LOGOUT)
