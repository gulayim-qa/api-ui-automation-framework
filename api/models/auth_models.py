from __future__ import annotations

from pydantic import BaseModel


class UserModel(BaseModel):
	application_id: str = ""
	contact_id: str
	iabs_client_id: str
	phone: str
	prospect_id: str
	url: str
	channel_id: str


class UserWithCards(UserModel):

	application_id: str = ""
	contact_id: str = 'be16c62f-ea7e-419d-9737-08ba0ba715a2'
	iabs_client_id: str = "4959379"
	phone: str = "998941775859"
	prospect_id: str = "82433c9c-3767-4c92-a5cd-039e0923a9f2"
	url: str = ""
	channel_id: str = "mobilebank"


class UserWithoutCards(UserModel):

	application_id: str = ""
	contact_id: str = "bd7e7c03-49ff-479b-b324-da709967ee2d"
	iabs_client_id: str = "16409881"
	phone: str = "998991231122"
	prospect_id: str = "0b7130fc-60a9-4f11-8817-85d2b4844e26"
	url: str = ""
	channel_id: str = "mobilebank"


class MakeURL(BaseModel):
	ctoken: str
	oauth: str
	lang: str = "ru"


class AppConfig(BaseModel):
	milestone: int = -1
	stage: int = -1
	amount: int = 0
	max_available_sum: int = 0
	original_amount: int = 0
	auto: bool = False
