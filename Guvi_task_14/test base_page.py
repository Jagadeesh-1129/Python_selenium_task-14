from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ElementNotFound(Exception):
    """Custom exception for missing elements."""
    pass

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)
        return self

    def find(self, by, value):
        try:
            return self.wait.until(EC.presence_of_element_located((by, value)))
        except Exception as e:
            raise ElementNotFound(f"Element not found: {value}") from e

    def click(self, by, value):
        el = self.find(by, value)
        el.click()
        return self

    def type(self, by, value, text: str):
        el = self.find(by, value)
        el.clear()
        el.send_keys(text)
        return self
