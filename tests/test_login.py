import pytest

@pytest.mark.login
def test_valid_login(login_page, catalog_page):
    login_page.login("bob@example.com", "10203040")
    assert catalog_page.get_all_product_titles(), "Product catalog not loaded"

@pytest.mark.login
def test_invalid_login(login_page):
    login_page.login("invalid", "wrongpass")
    assert "Invalid" in login_page.get_error() or "Username and password do not match" in login_page.get_error()

@pytest.mark.login
def test_logout(login_page, catalog_page):
    login_page.login("bob@example.com", "10203040")
    catalog_page.open_sort_menu()
    login_page.logout()
    assert login_page.wait.until(lambda d: login_page.driver.find_element(*login_page.LOGIN_BTN)), "Failed to logout"