from api.models.auth_models import TestUserWithProducts, TestUserWithoutProducts

TEST_USER_WITH_PRODUCTS = TestUserWithProducts()
TEST_USER_WITHOUT_PRODUCTS = TestUserWithoutProducts()

TEST_USERS = {
    "with_products": TEST_USER_WITH_PRODUCTS,
    "without_products": TEST_USER_WITHOUT_PRODUCTS
}
