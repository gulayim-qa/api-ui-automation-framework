import pytest
import allure


@pytest.mark.user_without_data
class TestUserWithoutOptions:

    @allure.title("User should be redirected to create new option if none exists")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        "entity",
        [(30, 7, 25_000_000, 50_000_000, 50_000_000, False)],
        indirect=True
    )
    def test_user_redirect_to_new_option_flow(self, entity, user, pages):
        page = pages.offer_selection

        page.page.goto(user.url)
        page.complete_flow_without_existing_option()

        page.url_should_be_creation_page()
