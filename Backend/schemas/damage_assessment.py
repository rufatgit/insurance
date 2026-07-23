from pydantic import BaseModel
from typing import Optional
from decimal import Decimal


class DamageAssessmentCreate(BaseModel):
    claim_id: int
    estimated_cost: Decimal
    approved_amount: Optional[Decimal] = None
    repair_shop: Optional[str] = None


class DamageAssessmentUpdate(BaseModel):
    estimated_cost: Optional[Decimal] = None
    approved_amount: Optional[Decimal] = None
    repair_shop: Optional[str] = None


class DamageAssessmentResponse(BaseModel):
    id: int
    claim_id: int
    estimated_cost: Decimal
    approved_amount: Optional[Decimal] = None
    repair_shop: Optional[str] = None

    class Config:
        from_attributes = True
