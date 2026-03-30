from playwright.sync_api import Page

from .form_creation import FormCreationPage
from .offer_selection import OfferSelectionPage


class Pages:
    def __init__(self, page: Page):
        self.form_creation = FormCreationPage(page)
        self.offer_selection = OfferSelectionPage(page)
