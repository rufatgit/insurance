from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import Claim, Policy, User
from Backend.schemas import ClaimCreate, ClaimUpdate, ClaimResponse
from Backend.security import get_current_user, require_owner_or_admin

router = APIRouter(tags=["Claims"], prefix="/claims")


@router.get("/", response_model=List[ClaimResponse])
def get_claims(db: Session = Depends(get_db)):
    return db.query(Claim).all()


@router.post("/", response_model=ClaimResponse)
def create_claim(claim: ClaimCreate, db: Session = Depends(get_db)):
    policy = db.query(Policy).filter(Policy.id == claim.policy_id).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    customer = db.query(User).filter(User.id == claim.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer (user) not found")

    new_claim = Claim(**claim.model_dump())

    db.add(new_claim)
    db.commit()
    db.refresh(new_claim)

    return new_claim


@router.put("/{id}", response_model=ClaimResponse)
def update_claim(
    id: int,
    claim_update: ClaimUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    claim = db.query(Claim).filter(Claim.id == id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    require_owner_or_admin(current_user, claim.customer_id)

    update_data = claim_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(claim, field, value)

    db.commit()
    db.refresh(claim)

    return claim


@router.delete("/{id}")
def delete_claim(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    claim = db.query(Claim).filter(Claim.id == id).first()

    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    require_owner_or_admin(current_user, claim.customer_id)

    db.delete(claim)
    db.commit()

    return {"message": f"Claim {id} deleted"}
