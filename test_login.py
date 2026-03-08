from playwright.sync_api import sync_playwright, Page

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://example.com")
#     print("Page title:", page.title())
#     page.wait_for_timeout(3000)  # wait 3 seconds
#     browser.close()

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()

#     # go to a practice sit 
#     page.goto("https://the-internet.herokuapp.com/")

#     # click on the link to the "Form Authentication" page
#     page.click("text=Form Authentication")  

#     # wait so we can see it 
#     page.wait_for_timeout(2000)  # wait 2 seconds

#     # type into the username and password fields
#     page.fill("#username", "tomsmith")
#     page.fill("#password", "SuperSecretPassword!")
#     page.click("button[type ='submit']")

#     page.wait_for_timeout(2000)  # wait 2 seconds

#     # ASSERTION - check that login worked
#     # After login, the page should show a success message
#     success_message = page.locator(".flash.success")
#     print("Success message visible:", success_message.is_visible())

#     # also check the URL chanfed to /secure
#     print("Current URL:", page.url)

#     browser.close()

def test_sucessful_login(page: Page):
    # go to the login page
    page.goto("https://the-internet.herokuapp.com/login")

    # fill in the correct credentials
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']") 

    # Asset login was successful
    assert page.locator(".flash.success").is_visible()
    assert page.url == "https://the-internet.herokuapp.com/secure"

def test_failed_login(page: Page):
    # go to the login page
    page.goto("https://the-internet.herokuapp.com/login")

    # fill in incorrect credentials
    page.fill("#username", "wronguser")
    page.fill("#password", "wrongpassword")
    page.click("button[type='submit']") 

    # Assert login failed
    assert page.locator(".flash.error").is_visible()


def test_page_title(page: Page):
    # check the login page has the correct title
    page.goto("https://the-internet.herokuapp.com/login")
    assert page.title() == "The Internet"

def test_missing_username(page: Page):
    # submit with no username or password
    page.goto("https://the-internet.herokuapp.com/login")
    page.click("button[type='submit']")
    assert page.locator(".flash.error").is_visible()

def test_logout(page: Page):
    # login then logout and check we're back at login page
    page.goto("https://the-internet.herokuapp.com/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    page.get_by_role("link", name="Logout").click()
    assert page.url == "https://the-internet.herokuapp.com/login"
