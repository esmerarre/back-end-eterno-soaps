from pydantic import BaseModel
from typing import Optional


class OrderDetailsBase(BaseModel):
    product_variant_id: Optional[int]
    product_name: Optional[str]
    quantity: int
    price: float
    stripe_price_id: Optional[str]


class OrderDetailsCreate(OrderDetailsBase):
    pass


class OrderDetailsRead(OrderDetailsBase):
    id: int
    total_price: Optional[float]

    class Config:
        from_attributes = True
