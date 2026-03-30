from __future__ import annotations

from pydantic import BaseModel


class Data(BaseModel):
    stage: str = "7"
    amount: int = 20_000_000
    max_available_sum: int = 50_000_000
    is_manual_auto_payment_needed: bool = False
    original_amount: int = 20_000_000


class PostApplication(BaseModel):
    data: Data = Data()
    id: str
    milestone: int = 30
    expires_at: str
    customer_id: str
    customer_type: str
    product_id: str
    prospect_id: str
    iabs_client_id: str
    contact_id: str
