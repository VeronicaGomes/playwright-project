import pytest
from playwright.sync_api import Page

def test_check_checkbox(page: Page):
    # go to the checkboxes page
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    # find the first checkbox and check it 
    checkbox = page.locator("input[type='checkbox']").nth(0)
    checkbox.check()

    # assert it is now checked
    assert checkbox.is_checked()

def test_uncheck_checkbox(page: Page):
    # go to the checkboxes page
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    # find the second checkbox (already checked) and uncheck it
    checkbox = page.locator("input[type='checkbox']").nth(1)
    checkbox.uncheck()

    # assert it is now unchecked
    assert not checkbox.is_checked()