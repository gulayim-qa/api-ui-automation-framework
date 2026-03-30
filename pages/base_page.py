import re
from typing import Callable

from playwright.sync_api import Page, expect

TIMEOUT = 6


class BasePage:
    def __init__(self, page: Page, url: str = None, language="ru"):
        self.page = page
        self.expect = expect
        self.language = language
        if url:
            self.out_url = url

        # common elements
        self.continue_button = self.page.locator("#next-btn")
        self.back_button = self.page.locator('button.back')
        self.code_input = self.page.locator("input[id='otpCode']")

    def _url(self):
        if self.out_url:
            return self.out_url
        return self.page.url

    def url_should_be_debit_card(self):
        self.expect(self.page).to_have_url(re.compile(r'https://example.com/api'))

    def url_should_be_hamkorstore(self):
        self.expect(self.page).to_have_url(re.compile(r'https://example.com/api'))

    class DropDown:
        def __init__(self, page: Page, locator, item_locator: Callable, item_menu):
            self.page = page
            self.base_el = self.page.locator(locator)
            self.item_locator = item_locator
            self.item_menu = self.page.locator(item_menu)

        def is_open(self):
            return self.item_menu.is_visible()

        def open(self):
            if not self.is_open():
                self.base_el.click()

        def close(self):
            if self.is_open():
                self.base_el.click()

        def select(self, item_name):
            self.open()
            el = self.page.locator(self.item_locator(item_name))
            el.click()

    def open(self):
        self.page.goto(self._url())
