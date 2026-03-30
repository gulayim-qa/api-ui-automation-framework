from time import sleep
from typing import Callable

from .base_page import BasePage


class OfferSelectionPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.option_card_button = lambda index: self.page.locator(
            f"(//*[@class=' payment_card'])[{index}]"
        )
        self.order_new_option_button = self.page.locator('(//*[@id="bank"])[2]')
        self.accept_button = self.page.locator("(//*[@id='next-btn'])[1]")
        self.reject_button = self.page.locator("button#reject")

        # offer selection page
        self.primary_option = self.page.locator('#bank')
        self.secondary_option = self.page.locator(
            "//*[@id='client']//*[contains(@class, 'MicroloanVariant_sum')]"
        )

    def select_offer(self, option: str = None) -> None:
        """
        Select available offer on selection page.
        option: primary / secondary / None
        """
        if option:
            self.primary_option.click() if option == "primary" else self.secondary_option.click()
        self.continue_button.click()

    def complete_flow_with_existing_option(self, otp: Callable, option: str = None) -> None:
        self.select_offer(option)
        self.option_card_button(1).click()
        self.continue_button.click()
        sleep(1)
        self.accept_button.click()
        self.code_input.fill(otp())
        self.continue_button.click()

    def complete_flow_without_existing_option(self) -> None:
        """Flow for user without available options."""
        self.continue_button.click()
        self.order_new_option_button.click()
        self.continue_button.click()
