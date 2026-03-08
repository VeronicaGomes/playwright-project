import pytest
from playwright.sync_api import Page

def test_valid_login(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    assert page.url == "https://www.saucedemo.com/inventory.html"

def test_invalid_login(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "invalid_user")
    page.fill("#password", "wrong_password")
    page.click("#login-button")
    assert page.locator("[data-test='error']").is_visible()

def   test_locked_out_user(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "locked_out_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    assert page.locator("[data-test='error']").is_visible()

def test_product_page_loads(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    # check products are visible
    assert page.locator(".inventory_item").count() == 6

def test_add_to_cart(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    # add first product to cart
    page.locator(".btn_inventory").first.click()
    # check cart badge shows 1 item
    assert page.locator(".shopping_cart_badge").text_content() == "1"

def test_remove_from_cart(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    # add then remove a product
    page.locator(".btn_inventory").first.click()
    page.locator(".btn_inventory").first.click()  # click again to remove
    # check cart badge is gone
    assert page.locator(".shopping_cart_badge").count() == 0


