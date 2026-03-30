from config.config import Config
from utils.base_service import BaseService
from .models import application_models as model


class EntityService(BaseService):
    def __init__(self, check_ok: bool = True):
        self.host = Config.APP_SERVICE
        self.check_ok = check_ok
        self.models = model

    def create_entity(self, entity_id: str, body: dict):
        return self.ApiRequest(
            url=f"/api/entities/{entity_id}",
            host=self.host,
            method="POST",
            json=body
        ).perform(check_ok=self.check_ok)

    def update_entity(self, entity_id: str, status: str):
        params = {"status": status}
        return self.ApiRequest(
            url=f"/api/entities/{entity_id}",
            host=self.host,
            method="PUT",
            params=params
        ).perform(check_ok=self.check_ok)

    def get_entity_by_id(self, entity_id: str):
        return self.ApiRequest(
            url=f"/api/entities/{entity_id}",
            host=self.host,
            method="GET"
        ).perform(check_ok=self.check_ok)

    def get_entities(self):
        return self.ApiRequest(
            url="/api/entities",
            host=self.host,
            method="GET"
        ).perform(check_ok=self.check_ok)

    def get_entity_list(self, params: dict):
        return self.ApiRequest(
            url="/api/entities/list",
            host=self.host,
            method="GET",
            params=params
        ).perform(check_ok=self.check_ok)
