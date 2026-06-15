import uuid

from pydantic import BaseModel


class CartItemCreate(BaseModel):
    product_id: uuid.UUID
    quantity: int = 1


class CartItemUpdate(BaseModel):
    quantity: int


class CartItemOut(BaseModel):
    id: uuid.UUID
    product_id: uuid.UUID
    quantity: int
    product: "ProductOut | None" = None

    model_config = {"from_attributes": True}


class CartOut(BaseModel):
    id: uuid.UUID
    items: list[CartItemOut] = []
    total_price: float = 0

    model_config = {"from_attributes": True}


from .product import ProductOut
