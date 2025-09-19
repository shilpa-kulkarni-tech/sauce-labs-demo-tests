import pytest

@pytest.mark.cart
def test_add_product_to_cart(login_page, catalog_page, product_details_page, cart_page):
    login_page.login("bob@example.com", "10203040")
    catalog_page.open_first_product()
    title = product_details_page.get_product_title()
    product_details_page.add_to_cart()
    product_details_page.go_back()
    cart_page.open_cart()
    assert title in cart_page.get_cart_items()