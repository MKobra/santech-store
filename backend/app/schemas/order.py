import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class OrderItemOut(BaseModel):
    id: uuid.UUID
    product_id: uuid.UUID
    quantity: int
    price: Decimal

    model_config = {"from_attributes": True}


class OrderOut(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    status: str
    total_price: Decimal
    created_at: datetime
    items: list[OrderItemOut] = []

    model_config = {"from_attributes": True}
