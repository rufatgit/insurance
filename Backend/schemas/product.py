from pydantic import BaseModel
from typing import Optional
from decimal import Decimal


class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    base_price: Decimal
    coverage_limit: Decimal


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    base_price: Optional[Decimal] = None
    coverage_limit: Optional[Decimal] = None


class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    base_price: Decimal
    coverage_limit: Decimal

    class Config:
        from_attributes = True
