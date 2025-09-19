import pytest
import allure
from utils.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.product_catalog_page import ProductCatalogPage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage
from config.config import Config
import os
import sys
sys.path.append(os.path.dirname(__file__))
def pytest_addoption(parser):
    """Add command line options for pytest"""
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        help="Platform to run tests on: android or ios"
    )

@pytest.fixture(scope="session")
def platform(request):
    """Get platform from command line"""
    return request.config.getoption("--platform")

@pytest.fixture(scope="function")
def driver(request, platform):
    """Create driver instance for each test"""
    driver_instance = None
    try:
        driver_instance = DriverFactory.get_driver(platform)
        driver_instance.implicitly_wait(Config.IMPLICIT_WAIT)
        yield driver_instance
    except Exception as e:
        allure.attach(str(e), name="Driver Setup Error", attachment_type=allure.attachment_type.TEXT)
        raise
    finally:
        if driver_instance:
            # Take screenshot on test failure
            if request.node.rep_call.failed:
                try:
                    screenshot_path = f"screenshots/failure_{request.node.name}.png"
                    os.makedirs("screenshots", exist_ok=True)
                    driver_instance.save_screenshot(screenshot_path)
                    allure.attach.file(screenshot_path, name="Failure Screenshot",
                                     attachment_type=allure.attachment_type.PNG)
                except Exception as e:
                    print(f"Failed to take screenshot: {e}")

            DriverFactory.quit_driver(driver_instance)

@pytest.fixture
def login_page(driver):
    """Create LoginPage instance"""
    return LoginPage(driver)

@pytest.fixture
def catalog_page(driver):
    """Create ProductCatalogPage instance"""
    return ProductCatalogPage(driver)

@pytest.fixture
def product_details_page(driver):
    """Create ProductDetailsPage instance"""
    return ProductDetailsPage(driver)

@pytest.fixture
def cart_page(driver):
    """Create CartPage instance"""
    return CartPage(driver)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Make test result available to fixtures"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
