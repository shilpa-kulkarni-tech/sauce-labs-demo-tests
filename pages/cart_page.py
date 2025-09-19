from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    CART_ICON = (AppiumBy.ACCESSIBILITY_ID, "test-Cart")
    CART_ITEMS = (AppiumBy.XPATH, "//android.widget.TextView[contains(@content-desc, 'test-Item title')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_ICON)).click()

    def get_cart_items(self):
        self.wait.until(EC.presence_of_all_elements_located(self.CART_ITEMS))
        return [el.text for el in self.driver.find_elements(*self.CART_ITEMS)]