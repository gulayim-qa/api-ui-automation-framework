from config.config import Config
from utils.base_service import BaseService
from .models import service_models as model


class ServiceAPI(BaseService):
    def __init__(self, token: str, check_ok: bool = True):
        self.token = token
        self.host = Config.API_BASE_URL
        self.check_ok = check_ok
        self.models = model

    def init_process(self, body: dict):
        return self._request(
            url="/api/process/init",
            method="POST",
            json=body
        )

    def confirm_process(self, body: dict):
        return self._request(
            url="/api/process/confirm",
            method="POST",
            json=body
        )

    def update_entity(self, body: dict):
        return self._request(
            url="/api/entity/update",
            method="POST",
            json=body
        )

    def update_extra_data(self, body: dict):
        return self._request(
            url="/api/entity/extra",
            method="POST",
            json=body
        )

    def get_entity(self, params: dict):
        return self._request(
            url="/api/entity",
            method="GET",
            params=params
        )

    def create_entity(self, body: dict):
        return self._request(
            url="/api/entity",
            method="POST",
            json=body
        )

    def _request(self, url: str, method: str, **kwargs):
        """
        Base request wrapper to avoid duplication
        """
        return self.ApiRequest(
            url=url,
            host=self.host,
            method=method,
            auth=self.BearerToken(self.token),
            **kwargs
        ).perform(check_ok=self.check_ok)
