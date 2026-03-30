from time import sleep

from api.auth_service import AuthService
from api.service_api import ServiceAPI
from api.models.auth_models import UserModel

from database.otp_tools import OtpTools
from database.user_data_tools import UserDataTools
from database.application_tools import ApplicationTools


class User:
    def __init__(self, user_data: UserModel, session, language: str = "ru"):
        self.auth_service = AuthService()
        self.user_data = user_data
        self.language = language

        self.auth_token = self._get_auth_token()
        self.client_token = self._get_client_token()
        self.url = self._build_url(language)

        self.session = session
        self.user_data_db = UserDataTools(session)
        self.application_db = ApplicationTools(session)
        self.otp_db = OtpTools(session)

    def _get_auth_token(self) -> str:
        return self.auth_service.get_authtoken().body["access_token"]

    def _get_client_token(self) -> str:
        payload = {"claims": self.user_data.dict()}
        return self.auth_service.get_ctoken(payload, self.auth_token).body["data"]

    def _build_url(self, language: str = "ru") -> str:
        params = self.auth_service.models.MakeURL(
            ctoken=self.client_token,
            oauth=self.auth_token,
            lang=language
        ).dict()
        return self.auth_service.make_url(params)

    def get_otp_code(self) -> str:
        sleep(2)
        return self.otp_db.get_code(self.user_data)

    def create_entity(self) -> None:
        """
        Create test entity via API if not exists.
        """
        entity = self.user_data_db.get_entity(self.user_data)
        if not entity:
            api = ServiceAPI(self.auth_token)

            response = api.init_process(
                api.models.InitRequest(ctoken=self.client_token).dict()
            ).body

            confirm_body = api.models.ConfirmRequest(
                code=self.get_otp_code(),
                ctoken=self.client_token,
                lang=self.language,
                process_id=response["data"]["process_id"]
            )

            api.confirm_process(confirm_body.dict())

    def delete_entity(self) -> None:
        self.user_data_db.delete_entity(self.user_data)

    def update_user_data(self) -> None:
        self.application_db.update_data(self.user_data)
