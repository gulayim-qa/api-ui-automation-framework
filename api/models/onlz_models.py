from __future__ import annotations

from typing import Any, List
from pydantic import BaseModel


class SignInit(BaseModel):
	ctoken: str
	lang: str = "ru"


class GetProductsParams(BaseModel):
	ctoken: str
	lang: str = "ru"


class OfferSign(BaseModel):
	code: str
	ctoken: str
	lang: str = 'ru'
	offer_code: str = '00001'
	offer_version_code: str = "3be5e11d-289e-4746-88f3-8ce5e5e79145"
	sign_id: str


class MicroloanUpdate(BaseModel):
	ctoken: str
	lang: str = "ru"
	agreementAccepted: bool = False
	amount: int = 20_000_000
	branch_code: int = 23
	calculation_type_code: str = 1
	term: int = 2
	milestone: int = -1
	payment_day: int = 1
	region_code: str = ""
	sphere_of_activity: str = "2"
	marital_status: str = "2"
	salary: int = 1_000_000
	card_id: str = ""
	is_manual_auto_payment_needed: bool = False
	is_auto_payment_enabled: bool = False
	contact_id: str
	id: str
	stage: str = "-1"
	iabs_client_id: str
	product_id: str = "1132"
	currency_type_code: str = "00"
	payment_type_code: str = "1"
	phone: str = ""
	notification_count: int = 0
	max_available_sum: int = 50000000
	base_percentage: int = 40
	expires_at: Any = None
	created_at: str = "0001-01-01T00:00:00Z"
	updated_at: str = "0001-01-01T00:00:00Z"
	is_document_required: bool = False
	is_income_required: bool = False
	prospect_id: str
	iabs_client_code: str = ""
	rs_client_id: str = ""
	credit_number: str = ""
	auto_payment_card_id: str = ""
	iabs_credit_id: str = ""
	calc_type_code: str = "1"


class AdditionalContact(BaseModel):
	name: str = "AutoTestFio"
	phone: str = "998123456789"


class UpdateAdditionalContacts(BaseModel):
	ctoken: str
	lang: str = "ru"
	additional_contacts: List[AdditionalContact] = [AdditionalContact()]
