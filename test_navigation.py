import pytest
from playwright.sync_api import Page

def login(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button") 

def test_open_burger_menu(page: Page):
    login(page)
    page.click("#react-burger-menu-btn")
    assert page.locator(".bm-menu-wrap").is_visible()

def test_logout_from_menu(page: Page):
    login(page)
    page.click("#react-burger-menu-btn")
    page.click("#logout_sidebar_link")
    assert page.url == "https://www.saucedemo.com/"

def test_navigaate_to_product_detail(page: Page):
    login(page)
    page.locator(".inventory_item_name").first.click()
    assert "inventory-item" in page.url

def test_go_back_from_product(page: Page):
    login(page)
    page.locator(".inventory_item_name").first.click()
    page.click("[data-test='back-to-products']")
    assert page.url == "https://www.saucedemo.com/inventory.html"

    

