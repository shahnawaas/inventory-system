from pydantic import BaseModel
from typing import List


class ProductCreate(BaseModel):
    sku: str
    name: str
    stock: int


class ProductResponse(BaseModel):
    id: int
    sku: str
    name: str
    stock: int

    class Config:
        orm_mode = True


class OrderItemRequest(BaseModel):
    sku: str
    quantity: int


class OrderCreate(BaseModel):
    idempotency_key: str
    items: List[OrderItemRequest]