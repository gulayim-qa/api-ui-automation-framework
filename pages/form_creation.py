import allure
from time import sleep
from typing import Callable

from .base_page import BasePage


class FormCreationPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.amount_input = self.page.locator(
            '//*[contains(@class, "OfficialSum_microloanSum")]//*[@id="sum"]'
        )

        self.activity_dropdown = self.DropDown(
            self.page,
            locator='//*[contains(@class, "SphereOfActivity")]/following-sibling::*[contains(@class, "DropDownSelector")]//button',
            item_locator=lambda x: f'(//*[contains(@class, "DropDownSelector_liWrapper")])[{x}]//li',
            item_menu='//*[contains(@class, "DropDownSelector_sphere_of_activity")]'
        )

        # additional details
        self.additional_name_input = self.page.locator('#fio')
        self.additional_number_input = self.page.locator('#phone')

        self.confirm_button = self.page.locator(
            "//*[contains(@class, 'ApproveCreditData_wrapper')]//*[@id='next-btn']"
        )
        self.back_to_catalog_button = self.page.locator(
            ".page-area__footer_alternative button#close"
        )
        self.accept_terms_button = self.page.locator(
            "//*[@id='signModal']//*[contains(@class, 'Button_primaryActiveOn')]"
        )
        self.submit_button = self.page.locator(
            "//*[contains(@class, 'TextBlock_modalAlternative')]//*[@id='next-btn']"
        )

    @allure.step("Fill additional details")
    def fill_additional_details(self, full_name: str, phone_number: str) -> None:
        self.additional_name_input.fill(full_name)
        self.additional_number_input.fill(phone_number)

    @allure.step("Complete form submission flow")
    def complete_form(self, otp: Callable = None) -> None:
        """
        Complete form flow with or without OTP confirmation.
        """
        sleep(1)
        self.continue_button.click()

        self.amount_input.fill("1234567")
        self.activity_dropdown.select(5)
        self.continue_button.click()

        self.fill_additional_details("Test User", "123456789")
        self.continue_button.click()

        if otp:
            self.accept_terms_button.click()
            code = otp()
            self.code_input.fill(code)

        self.confirm_button.click()
        sleep(1)

        self.submit_button.click()
        sleep(1)

        self.continue_button.click()
        self.back_to_catalog_button.click()
