from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import ClaimPayment, Claim
from Backend.schemas import ClaimPaymentCreate, ClaimPaymentUpdate, ClaimPaymentResponse
from Backend.security import get_current_user, require_staff
from Backend.models import User

router = APIRouter(prefix="/claim-payments", tags=["Claim Payments"])


@router.get("/", response_model=List[ClaimPaymentResponse])
def get_claim_payments(db: Session = Depends(get_db)):
    return db.query(ClaimPayment).all()


@router.post("/", response_model=ClaimPaymentResponse)
def create_claim_payment(payment: ClaimPaymentCreate, db: Session = Depends(get_db)):
    claim = db.query(Claim).filter(Claim.id == payment.claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    new_payment = ClaimPayment(**payment.model_dump())

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment


@router.put("/{id}", response_model=ClaimPaymentResponse)
def update_claim_payment(
    id: int,
    payment_update: ClaimPaymentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    payment = db.query(ClaimPayment).filter(ClaimPayment.id == id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Claim payment not found")
    require_staff(current_user)

    update_data = payment_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(payment, field, value)

    db.commit()
    db.refresh(payment)

    return payment


@router.delete("/{id}")
def delete_claim_payment(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    payment = db.query(ClaimPayment).filter(ClaimPayment.id == id).first()

    if not payment:
        raise HTTPException(status_code=404, detail="Claim payment not found")
    require_staff(current_user)

    db.delete(payment)
    db.commit()

    return {"message": f"Claim payment {id} deleted"}
