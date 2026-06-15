import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class ProductImageOut(BaseModel):
    id: uuid.UUID
    url: str
    is_primary: bool

    model_config = {"from_attributes": True}


class ProductCreate(BaseModel):
    name: str
    slug: str
    description: str | None = None
    price: Decimal
    old_price: Decimal | None = None
    category_id: uuid.UUID
    stock: int = 0


class ProductOut(BaseModel):
    id: uuid.UUID
    name: str
    slug: str
    description: str | None
    price: Decimal
    old_price: Decimal | None
    category_id: uuid.UUID
    stock: int
    is_active: bool
    created_at: datetime
    images: list[ProductImageOut] = []

    model_config = {"from_attributes": True}


class ProductList(BaseModel):
    items: list[ProductOut]
    total: int
    page: int
    limit: int
