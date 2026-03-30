import allure
from collections import namedtuple
from requests import ReadTimeout, Request, Session


class BaseService:
    class ApiRequest(Request):
        def __init__(self, url: str, host: str, method: str = "GET", **kwargs):
            self._host = host
            self._path = url
            self._url = f"{self._host}{self._path}"
            super().__init__(url=self._url, method=method, **kwargs)

            self.prepared_request = self.prepare()
            self.session = Session()
            self.response = None

        @allure.step("Perform API request")
        def perform(self, timeout: int = 30, check_ok: bool = False):
            allure.attach(
                repr(self.prepared_request.headers),
                name=f"{self.method} {self.url} request headers",
                attachment_type=allure.attachment_type.JSON
            )
            allure.attach(
                repr(self.prepared_request.body),
                name=f"{self.method} {self.url} request body",
                attachment_type=allure.attachment_type.JSON
            )

            if self.params:
                allure.attach(
                    repr(self.params),
                    name=f"{self.method} {self.url} request params",
                    attachment_type=allure.attachment_type.TEXT
                )

            try:
                self.response = self.session.send(
                    self.prepared_request,
                    verify=False,
                    timeout=timeout
                )
            except ReadTimeout as error:
                raise error

            allure.attach(
                repr(self.response.headers),
                name=f"{self.method} {self.url} response headers",
                attachment_type=allure.attachment_type.JSON
            )
            allure.attach(
                repr(self.response.text),
                name=f"{self.method} {self.url} response body",
                attachment_type=allure.attachment_type.JSON
            )

            decoded_body = ""
            if self.response.content:
                try:
                    decoded_body = self.response.json()
                except Exception:
                    decoded_body = self.response.text

            if check_ok and not self.response.ok:
                raise ValueError(
                    f"Request {self.method} {self._path} failed. "
                    f"Status: {self.response.status_code}. "
                    f"Response: {decoded_body}"
                )

            Response = namedtuple("Response", ["status", "body"])
            return Response(self.response.status_code, decoded_body)

    class BearerToken:
        def __init__(
            self,
            token: str,
            device_id: str = "",
            auth_name: str = "Authorization",
            **kwargs
        ):
            self._token = token
            self._auth_name = auth_name
            self._device_id = device_id
            self._new_header_params = kwargs
            self._bearer_word = (
                kwargs.get("bearer_word")
                if isinstance(kwargs.get("bearer_word"), str)
                else "Bearer "
            )

        def __call__(self, request):
            request.headers[self._auth_name] = f"{self._bearer_word}{self._token}"
            request.headers["X-Device-ID"] = self._device_id
            request.headers["X-App-Version"] = "1.0.0"
            request.headers["X-Language"] = "en"
            request.headers.update(self._new_header_params)
            return request
