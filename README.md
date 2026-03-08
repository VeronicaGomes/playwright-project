# Playwright Test Suite

Automated test suite built with Python and Playwright, covering real-world web application scenarios.

## Tech Stack
- Python 3.14
- Playwright
- Pytest

## Test Coverage

### test_login.py
Tests for login functionality on [The Internet](https://the-internet.herokuapp.com)
- Valid login
- Invalid login
- Missing username
- Page title
- Logout

### test_checkbox.py
Tests for checkbox interactions
- Check a checkbox
- Uncheck a checkbox

### test_saucedemo.py
Tests for [SauceDemo](https://www.saucedemo.com) e-commerce site
- Valid login
- Invalid login
- Locked out user
- Product page loads
- Add to cart
- Remove from cart
- Sort products by price
- Checkout flow

### test_navigation.py
Tests for navigation and menu interactions
- Open burger menu
- Logout from menu
- Navigate to product detail
- Go back from product

## How to Run

### Install dependencies
```
pip install playwright
playwright install
pip install pytest-playwright
```

### Run all tests
```
py -m pytest -v
```

### Run a specific file
```
py -m pytest test_login.py -v
```

### Run with browser visible
```
py -m pytest -v --headed
```
```

Save with `Ctrl + S`, then push to GitHub:
```
git add .
git commit -m "Add README"
git push