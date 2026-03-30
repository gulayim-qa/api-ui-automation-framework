# При необходимости можно будет вернуть os.getenv

class Config:
    DB_USER = "test_user"
    DB_PASSWORD = "test_password"
    DB_PORT = 5432
    DB_HOST = "localhost"

    WSO2_URL = "https://example.com/oauth2/token"
    WSO2_KEY = "test_client_id"
    WSO2_SECRET = "test_client_secret"

    SECURITY_SERVICE_URL = "https://example.com/api/token"
    WEBVIEW_URL = "https://example.com"
    API_ONLZ_URL = "https://example.com/api"
    APP_SERVICE = "https://example.com/api"
