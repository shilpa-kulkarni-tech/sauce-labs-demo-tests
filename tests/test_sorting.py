import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.sorting
def test_sort_by_price(login_page, catalog_page):
    login_page.login("bob@example.com", "10203040")
    catalog_page.open_sort_menu()
    driver = catalog_page.driver
    sort_option = (By.XPATH, "//android.widget.TextView[@text='Price (low to high)']")
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(sort_option)).click()
    prices = []
    for el in catalog_page.driver.find_elements(*catalog_page.PRODUCT_LIST):
        ptext = el.find_element(By.XPATH, "../following-sibling::android.view.ViewGroup//android.widget.TextView[contains(@content-desc, 'test-Price')]").text
        prices.append(float(ptext.replace("$", "")))
    assert prices == sorted(prices)