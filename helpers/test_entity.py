from time import sleep
import jwt

from api.service_api import ServiceAPI
from api.entity_service import EntityService
from .user import TestUser
from api.models.auth_models import EntityConfig


class TestEntity:
    def __init__(self, user: TestUser, entity_config: EntityConfig):
        self.user = user
        self.entity_config = entity_config
        self.entity_service = EntityService()
        self.api_service = ServiceAPI(self.user.auth_token)

    def get_entity_data(self):
        params = self.api_service.models.GetEntityParams(
            ctoken=self.user.client_token,
            lang=self.user.language
        )
        entity = self.api_service.get_entity(params.dict()).body
        return entity

    def recreate_entity(self):
        self.user.application_db.delete_entity(self.user.user_data)

        entity_token = self.get_entity_data()["data"]["token"]
        entity_id = jwt.decode(
            entity_token,
            algorithms=["HS256"],
            options={"verify_signature": False}
        )["entity_id"]

        update_body = self.api_service.models.EntityUpdate(
            ctoken=entity_token,
            lang=self.user.language,
            amount=self.entity_config.amount,
            max_available_value=self.entity_config.max_available_value,
            contact_id=self.user.user_data.contact_id,
            id=entity_id,
            client_id=self.user.user_data.client_id,
            profile_id=self.user.user_data.profile_id,
            original_amount=self.entity_config.original_amount
        )
        self.api_service.update_entity(update_body.dict())

        update_extra_body = self.api_service.models.UpdateExtraData(ctoken=entity_token)
        self.api_service.update_extra_data(update_extra_body.dict())

        entity = self.entity_service.get_entity_by_id(entity_id).body
        entity["data"].pop("data", None)
        entity["data"].pop("status", None)

        post_entity_data = self.entity_service.models.EntityData(
            amount=self.entity_config.amount,
            auto_processing=self.entity_config.auto_processing,
            max_available_value=self.entity_config.max_available_value,
            original_amount=self.entity_config.original_amount,
            stage=str(self.entity_config.stage)
        )
        post_entity_body = self.entity_service.models.PostEntity(
            data=post_entity_data,
            status=self.entity_config.status,
            **entity["data"]
        )
        self.entity_service.post_entity_by_id(entity_id, post_entity_body.dict())

    def prepare_entity(self):
        if self.entity_config.status == -1 and self.entity_config.stage == -1:
            self.user.application_db.delete_entity(self.user.user_data)
        elif self.entity_config.status == 30 and self.entity_config.stage == 7:
            self.recreate_entity()

    def delete_entity(self, timeout: int = 30):
        while timeout:
            entities = self.entity_service.get_entity_list(
                {"profile_id": self.user.user_data.profile_id}
            ).body

            entities_to_delete = [
                item["id"] for item in entities["data"] if item["status"] < 50
            ]

            if not entities_to_delete:
                return

            for entity_id in entities_to_delete:
                self.user.application_db.delete_entity_by_id(entity_id)

            sleep(3)
            timeout -= 1

    def check_entity_stage(self, expected_stage):
        actual_stage = self.get_entity_data()["data"]["entity"]["stage"]
        assert actual_stage == expected_stage, (
            f"Expected stage is {expected_stage}, but current is {actual_stage}"
        )
