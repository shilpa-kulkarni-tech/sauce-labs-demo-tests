from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductCatalogPage:
    PRODUCT_LIST = (AppiumBy.XPATH, "//android.widget.TextView[contains(@content-desc, 'test-Item title')]")
    FIRST_PRODUCT = (AppiumBy.XPATH, "(//android.widget.TextView[contains(@content-desc, 'test-Item title')])[1]")
    SORT_BTN = (AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_first_product(self):
        self.wait.until(EC.element_to_be_clickable(self.FIRST_PRODUCT)).click()

    def get_all_product_titles(self):
        self.wait.until(EC.presence_of_all_elements_located(self.PRODUCT_LIST))
        return [el.text for el in self.driver.find_elements(*self.PRODUCT_LIST)]

    def open_sort_menu(self):
        self.wait.until(EC.element_to_be_clickable(self.SORT_BTN)).click()