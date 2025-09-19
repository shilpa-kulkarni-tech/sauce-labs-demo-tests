import pytest

@pytest.mark.catalog
def test_open_catalog_and_product_details(login_page, catalog_page, product_details_page):
    login_page.login("bob@example.com", "10203040")
    titles = catalog_page.get_all_product_titles()
    assert titles, "No products found"
    catalog_page.open_first_product()
    title = product_details_page.get_product_title()
    price = product_details_page.get_product_price()
    assert title in titles
    assert price.startswith("$")