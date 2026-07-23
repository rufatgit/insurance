from pydantic import BaseModel
from typing import Optional
from decimal import Decimal


class InvestigationCreate(BaseModel):
    claim_id: int
    employee_id: int
    fault_percentage: Decimal
    decision: str
    notes: Optional[str] = None


class InvestigationUpdate(BaseModel):
    fault_percentage: Optional[Decimal] = None
    decision: Optional[str] = None
    notes: Optional[str] = None


class InvestigationResponse(BaseModel):
    id: int
    claim_id: int
    employee_id: int
    fault_percentage: Decimal
    decision: str
    notes: Optional[str] = None

    class Config:
        from_attributes = True
