from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ClaimEvidenceCreate(BaseModel):
    claim_id: int
    description: str


class ClaimEvidenceUpdate(BaseModel):
    description: Optional[str] = None


class ClaimEvidenceResponse(BaseModel):
    id: int
    claim_id: int
    description: str
    submitted_at: datetime

    class Config:
        from_attributes = True
