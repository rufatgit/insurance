from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import ClaimEvidence, Claim
from Backend.schemas import (
    ClaimEvidenceCreate,
    ClaimEvidenceUpdate,
    ClaimEvidenceResponse,
)
from Backend.security import get_current_user, require_staff
from Backend.models import User

router = APIRouter(prefix="/claim-evidence", tags=["Claim Evidence"])


@router.get("/", response_model=List[ClaimEvidenceResponse])
def get_claim_evidence(db: Session = Depends(get_db)):
    return db.query(ClaimEvidence).all()


@router.post("/", response_model=ClaimEvidenceResponse)
def create_claim_evidence(evidence: ClaimEvidenceCreate, db: Session = Depends(get_db)):
    claim = db.query(Claim).filter(Claim.id == evidence.claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    new_evidence = ClaimEvidence(**evidence.model_dump())

    db.add(new_evidence)
    db.commit()
    db.refresh(new_evidence)

    return new_evidence


@router.put("/{id}", response_model=ClaimEvidenceResponse)
def update_claim_evidence(
    id: int,
    evidence_update: ClaimEvidenceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    evidence = db.query(ClaimEvidence).filter(ClaimEvidence.id == id).first()

    if not evidence:
        raise HTTPException(status_code=404, detail="Claim evidence not found")

    require_staff(current_user)

    update_data = evidence_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(evidence, field, value)

    db.commit()
    db.refresh(evidence)

    return evidence


@router.delete("/{id}")
def delete_claim_evidence(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    evidence = db.query(ClaimEvidence).filter(ClaimEvidence.id == id).first()

    if not evidence:
        raise HTTPException(status_code=404, detail="Claim evidence not found")

    require_staff(current_user)

    db.delete(evidence)
    db.commit()

    return {"message": f"Claim evidence {id} deleted"}
