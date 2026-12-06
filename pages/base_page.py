from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Общие ожидания для всех страниц."""

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.wait.until(lambda d: d.find_element(*locator))

    def click(self, locator):
        self.find(locator).click()
