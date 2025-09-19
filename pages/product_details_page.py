from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductDetailsPage:
    TITLE = (AppiumBy.ACCESSIBILITY_ID, "test-Item title")
    PRICE = (AppiumBy.ACCESSIBILITY_ID, "test-Price")
    ADD_TO_CART = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    BACK_BTN = (AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_product_title(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE)).text

    def get_product_price(self):
        return self.wait.until(EC.visibility_of_element_located(self.PRICE)).text

    def add_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_TO_CART)).click()

    def go_back(self):
        self.wait.until(EC.element_to_be_clickable(self.BACK_BTN)).click()