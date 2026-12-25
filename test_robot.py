import requests
from playwright.sync_api import Page, expect

def test_website_data():
    url = "https://" + "httpbin.org/get"
    response = requests.get(url)
    assert response.status_code == 200

def test_shop_login_and_cart(page: Page):
    shop_url = "https://" + "saucedemo.com"
    page.goto(shop_url)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    expect(page.locator(".title")).to_have_text("Products")
    page.click("#add-to-cart-sauce-labs-backpack")
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

def test_invalid_login(page: Page):
    shop_url = "https://" + "saucedemo.com"
    page.goto(shop_url)
    page.fill("#user-name", "locked_out_user")
    page.fill("#password", "wrong_password")
    page.click("#login-button")

    error_banner = page.locator("[data-test='error']")
    expect(error_banner).to_be_visible()
    expect(error_banner).to_contain_text("Username and password do not match")
