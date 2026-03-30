from config.config import Config
from utils.base_service import BaseService
from .models import auth_models as model


class AuthService(BaseService):
    def __init__(self, check_ok: bool = True):
        self.host = Config.APP_SERVICE
        self.security_service_host = Config.SECURITY_SERVICE_URL
        self.auth_host = Config.WSO2_URL
        self.webview_host = Config.WEBVIEW_URL
        self.check_ok = check_ok
        self.models = model

    def get_client_token(self, user_data: dict, auth_token: str):
        return self.ApiRequest(
            url="/api/token",
            host=self.security_service_host,
            method="POST",
            json=user_data,
            auth=self.BearerToken(auth_token)
        ).perform(check_ok=self.check_ok)

    def get_auth_token(self):
        credentials = base64.b64encode(
            f"{Config.WSO2_KEY}:{Config.WSO2_SECRET}".encode("UTF-8")
        ).decode("UTF-8")

        return self.ApiRequest(
            url="/oauth/token",
            host=self.auth_host,
            method="POST",
            json={},
            auth=self.BearerToken(credentials, bearer_word="Basic ")
        ).perform(check_ok=self.check_ok)

    def build_url(self, params: dict) -> str:
        prepared_url = self.ApiRequest(
            url="/webview",
            host=self.webview_host,
            method="GET",
            params=params
        ).prepared_request.url

        return prepared_url
