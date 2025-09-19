from selenium.webdriver.support.ui import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def take_screenshot(self, name="screenshot.png"):
        self.driver.save_screenshot(name)