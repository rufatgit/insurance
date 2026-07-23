from pydantic import BaseModel
from typing import Optional
from datetime import date
from enum import Enum


class ClaimStatus(str, Enum):
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    PAID = "paid"


class ClaimCreate(BaseModel):
    policy_id: int
    customer_id: int
    accident_date: date
    location: str
    description: Optional[str] = None


class ClaimUpdate(BaseModel):
    location: Optional[str] = None
    description: Optional[str] = None
    status: Optional[ClaimStatus] = None


class ClaimResponse(BaseModel):
    id: int
    policy_id: int
    customer_id: int
    accident_date: date
    location: str
    description: Optional[str] = None
    status: ClaimStatus

    class Config:
        from_attributes = True
