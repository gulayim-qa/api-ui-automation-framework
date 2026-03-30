import pytest
import allure


@pytest.mark.user_with_data
class TestUserFlow:

    @allure.title("Flow when user creates entity and confirms action with verification")
    @pytest.mark.parametrize("entity", [(-1, -1, 0, 0, 0, False)], indirect=True)
    def test_create_entity_with_verification(self, entity, user, prepare_entity, pages):
        page = pages.form_creation

        page.page.goto(user.url)
        page.continue_button.click()
        user.update_user_data()
        page.complete_form()

        page.url_should_be_home_page()
        entity.check_entity_stage("-2")

    @allure.title("Flow when user creates entity without pre-created data")
    @pytest.mark.parametrize("entity", [(-1, -1, 0, 0, 0, False)], indirect=True)
    def test_create_entity_without_preconditions(self, entity, delete_entity, user, pages):
        page = pages.form_creation

        page.page.goto(user.url)
        page.continue_button.click()
        user.update_user_data()
        page.complete_form(otp=lambda: user.get_otp_code())

        page.url_should_be_home_page()
        entity.check_entity_stage("-2")

    @allure.title("Flow to complete action in different ways")
    @pytest.mark.parametrize(
        "entity, option",
        [
            ((30, 7, 25_000_000, 25_000_000, 25_000_000, False), None),
            ((30, 7, 25_000_000, 20_000_000, 25_000_000, False), None),
            ((30, 7, 25_000_000, 50_000_000, 25_000_000, False), "primary"),
            ((30, 7, 25_000_000, 50_000_000, 25_000_000, False), "secondary"),
        ],
        indirect=["entity"]
    )
    def test_complete_flow(self, entity, pages, user, option):
        page = pages.offer_selection

        page.page.goto(user.url)
        page.complete_flow_with_existing_option(
            otp=lambda: user.get_otp_code(),
            option=option
        )

        page.url_should_be_home_page()
        entity.check_entity_stage("11")

    @allure.title("Flow to reject action")
    @pytest.mark.parametrize(
        "entity",
        [(30, 7, 25_000_000, 25_000_000, 25_000_000, False)],
        indirect=True
    )
    def test_reject_flow(self, entity, pages, user):
        page = pages.offer_selection

        page.page.goto(user.url)
        page.reject_offer()

        page.url_should_be_home_page()
        entity.check_entity_stage("-1")
