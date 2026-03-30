from playwright.sync_api import sync_playwright

from helpers.user import TestUser
from pages.pages import Pages


def run_demo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        url = "https://example.com"
        page.goto(url)
        pages = Pages(page)
        pages.form_creation.continue_button.click()

        browser.close()


if __name__ == "__main__":
    run_demo()
