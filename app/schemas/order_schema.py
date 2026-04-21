from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.schemas.order_details_schema import OrderDetailsRead


class OrderBase(BaseModel):
    shipping_address: Optional[str]
    order_email: Optional[str]


class OrderCreate(OrderBase):
    pass


class OrderRead(OrderBase):
    id: int
    order_status: str
    amount: float
    currency: Optional[str]
    order_date: datetime
    customer_name: Optional[str]
    customer_email: Optional[str]
    stripe_session_id: Optional[str]
    details: List[OrderDetailsRead]

    class Config:
        from_attributes = True
