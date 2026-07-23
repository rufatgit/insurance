from pydantic import BaseModel
from typing import Optional
from datetime import date
from decimal import Decimal
from enum import Enum


class PolicyStatus(str, Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class PolicyCreate(BaseModel):
    customer_id: int
    vehicle_id: int
    product_id: int
    policy_number: str
    start_date: date
    end_date: date
    premium_amount: Decimal
    status: Optional[PolicyStatus] = PolicyStatus.ACTIVE


class PolicyUpdate(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[PolicyStatus] = None
    premium_amount: Optional[Decimal] = None


class PolicyResponse(BaseModel):
    id: int
    customer_id: int
    vehicle_id: int
    product_id: int
    policy_number: str
    start_date: date
    end_date: date
    status: PolicyStatus
    premium_amount: Decimal

    class Config:
        from_attributes = True
