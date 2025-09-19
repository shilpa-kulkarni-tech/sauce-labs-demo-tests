import pytest
import allure
from config.config import Config
import time

@allure.epic("End-to-End Testing")
@allure.feature("Complete User Journey")
class TestE2EWorkflow:

    @allure.story("Complete Shopping Flow")
    @allure.title("Test complete user journey from login to cart")
    @allure.description("Test the complete user workflow: login, browse products, add to cart, verify cart")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_complete_shopping_workflow(self, login_page, catalog_page, product_details_page, cart_page):
        """Test complete end-to-end shopping workflow"""

        with allure.step("Step 1: Login with valid credentials"):
            login_page.login(
                Config.VALID_CREDENTIALS["username"],
                Config.VALID_CREDENTIALS["password"]
            )
            assert catalog_page.is_catalog_page_displayed(), "Should be logged in successfully"
            login_page.take_screenshot("01_login_success")

        with allure.step("Step 2: Browse product catalog"):
            products = catalog_page.get_product_items()
            assert len(products) > 0, "Product catalog should display products"
            catalog_page.take_screenshot("02_product_catalog")

        with allure.step("Step 3: Apply sorting to organize products"):
            catalog_page.sort_by_price_ascending()
            time.sleep(2)
            catalog_page.take_screenshot("03_sorted_products")

        with allure.step("Step 4: View product details"):
            catalog_page.click_first_product()
            assert product_details_page.is_product_details_page_displayed(), "Product details should be displayed"

            product_name = product_details_page.get_product_name()
            product_price = product_details_page.get_product_price()

            allure.attach(product_name, name="Selected Product", attachment_type=allure.attachment_type.TEXT)
            allure.attach(product_price, name="Product Price", attachment_type=allure.attachment_type.TEXT)
            product_details_page.take_screenshot("04_product_details")

        with allure.step("Step 5: Add product to cart"):
            product_details_page.add_to_cart()
            product_details_page.take_screenshot("05_added_to_cart")

        with allure.step("Step 6: Navigate back to catalog"):
            product_details_page.go_back()
            assert catalog_page.is_catalog_page_displayed(), "Should return to catalog"

        with allure.step("Step 7: Open and verify cart"):
            catalog_page.open_cart()
            assert cart_page.is_cart_page_displayed(), "Cart should be displayed"

            cart_items = cart_page.get_cart_item_names()
            assert len(cart_items) > 0, "Cart should contain the added product"
            assert any(product_name in item for item in cart_items), f"Product '{product_name}' should be in cart"
            cart_page.take_screenshot("06_cart_verification")

        with allure.step("Step 8: Continue shopping and logout"):
            cart_page.continue_shopping()
            assert catalog_page.is_catalog_page_displayed(), "Should return to catalog"

            catalog_page.logout()
            assert login_page.is_login_page_displayed(), "Should return to login page after logout"
            login_page.take_screenshot("07_logout_success")

@allure.epic("Smoke Testing")
@allure.feature("Critical Path Tests")
class TestSmokeTests:

    @allure.story("App Launch")
    @allure.title("Test app launches successfully")
    @allure.description("Verify that the app launches and displays the login screen")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    def test_app_launch(self, login_page):
        """Test that app launches successfully and shows login screen"""
        with allure.step("Verify app launches and login screen is displayed"):
            assert login_page.is_login_page_displayed(), "Login screen should be displayed on app launch"

        login_page.take_screenshot("app_launch_success")

    @allure.story("Basic Login")
    @allure.title("Test basic login functionality")
    @allure.description("Verify basic login works for smoke testing")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    def test_basic_login_smoke(self, login_page, catalog_page):
        """Smoke test for basic login functionality"""
        with allure.step("Perform login"):
            login_page.login(
                Config.VALID_CREDENTIALS["username"],
                Config.VALID_CREDENTIALS["password"]
            )

        with allure.step("Verify login success"):
            assert catalog_page.is_catalog_page_displayed(), "Should reach product catalog after login"

        catalog_page.take_screenshot("basic_login_smoke")

    @allure.story("Basic Navigation")
    @allure.title("Test basic app navigation")
    @allure.description("Verify basic navigation between screens works")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_basic_navigation_smoke(self, login_page, catalog_page, product_details_page):
        """Smoke test for basic app navigation"""
        with allure.step("Login and navigate to catalog"):
            login_page.login(
                Config.VALID_CREDENTIALS["username"],
                Config.VALID_CREDENTIALS["password"]
            )
            assert catalog_page.is_catalog_page_displayed(), "Should be in catalog"

        with allure.step("Navigate to product details"):
            catalog_page.click_first_product()
            assert product_details_page.is_product_details_page_displayed(), "Should display product details"

        with allure.step("Navigate back to catalog"):
            product_details_page.go_back()
            assert catalog_page.is_catalog_page_displayed(), "Should return to catalog"

        catalog_page.take_screenshot("basic_navigation_smoke")
