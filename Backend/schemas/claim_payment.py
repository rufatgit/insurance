from pydantic import BaseModel
from typing import Optional
from decimal import Decimal
from datetime import date
from enum import Enum


class ClaimPaymentStatus(str, Enum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"


class ClaimPaymentCreate(BaseModel):
    claim_id: int
    amount: Decimal
    payment_date: Optional[date] = None


class ClaimPaymentUpdate(BaseModel):
    amount: Optional[Decimal] = None
    payment_date: Optional[date] = None
    status: Optional[ClaimPaymentStatus] = None


class ClaimPaymentResponse(BaseModel):
    id: int
    claim_id: int
    amount: Decimal
    payment_date: Optional[date] = None
    status: ClaimPaymentStatus

    class Config:
        from_attributes = True
