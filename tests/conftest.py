import pytest
from playwright.sync_api import Page

from api.models.auth_models import EntityConfig
from pages.pages import Pages
from helpers.user import TestUser
from helpers.test_entity import TestEntity
from utils.users import USER_WITH_DATA, USER_WITHOUT_DATA
from utils.sql_connect import SQLConnect


def pytest_addoption(parser):
    """
    Add custom CLI arguments
    """
    parser.addoption("--language", action="store", default="ru")
    parser.addoption("--app_version", default="3.0")


def pytest_generate_tests(metafunc):
    """
    Add parametrization for test execution
    """
    language_value = metafunc.config.option.language.split(",")
    app_version_value = metafunc.config.option.app_version.split(",")
    # Can be used later if parametrization is needed
    # metafunc.parametrize("language", language_value)
    # metafunc.parametrize("app_version", app_version_value)


@pytest.fixture(scope="session")
def app_version(request):
    yield request.config.getoption("--app_version")


@pytest.fixture(scope="session")
def language(request):
    yield request.config.getoption("--language")


@pytest.fixture(scope="session")
def sql_connect():
    print("\nSQL connect")
    sql_connect = SQLConnect()

    yield sql_connect.sessions

    print("SQL disconnect")
    sql_connect.close_session()


@pytest.fixture(scope="function")
def prepare_entity(sql_connect, user):
    user.create_entity()
    print("Create entity")
    yield
    user.delete_entity()


@pytest.fixture(scope="function")
def delete_entity(sql_connect, user):
    user.delete_entity()
    print("Delete entity")
    yield
    user.delete_entity()


@pytest.fixture(scope="function")
def entity(request, user) -> TestEntity:
    config = EntityConfig(
        status=request.param[0],
        stage=request.param[1],
        amount=request.param[2],
        max_available_value=request.param[3],
        original_amount=request.param[4],
        auto_processing=request.param[5]
    )
    entity = TestEntity(user, config)
    entity.prepare_entity()
    yield entity
    entity.delete_entity()


@pytest.fixture(scope="function")
def user(sql_connect, request, language) -> TestUser:
    user_type = (
        USER_WITH_DATA
        if request.node.get_closest_marker("user_with_data")
        else USER_WITHOUT_DATA
    )
    user = TestUser(user_type, sql_connect, language)
    yield user


@pytest.fixture(scope="function")
def pages(page: Page):
    page.set_default_timeout(15000)
    yield Pages(page)
