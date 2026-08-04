from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import Investigation, Claim, Employee, User
from Backend.schemas import (
    InvestigationCreate,
    InvestigationUpdate,
    InvestigationResponse,
)
from Backend.security import get_current_user, require_staff

router = APIRouter(prefix="/investigations", tags=["Investigations"])


@router.get("/", response_model=List[InvestigationResponse])
def get_investigations(db: Session = Depends(get_db)):
    return db.query(Investigation).all()


@router.post("/", response_model=InvestigationResponse)
def create_investigation(
    investigation: InvestigationCreate, db: Session = Depends(get_db)
):
    claim = db.query(Claim).filter(Claim.id == investigation.claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    employee = (
        db.query(Employee).filter(Employee.id == investigation.employee_id).first()
    )
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    new_investigation = Investigation(**investigation.model_dump())

    db.add(new_investigation)
    db.commit()
    db.refresh(new_investigation)

    return new_investigation


@router.put("/{id}", response_model=InvestigationResponse)
def update_investigation(
    id: int,
    investigation_update: InvestigationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    investigation = db.query(Investigation).filter(Investigation.id == id).first()

    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")

    require_staff(current_user)

    update_data = investigation_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(investigation, field, value)

    db.commit()
    db.refresh(investigation)

    return investigation


@router.delete("/{id}")
def delete_investigation(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    investigation = db.query(Investigation).filter(Investigation.id == id).first()

    if not investigation:
        raise HTTPException(status_code=404, detail="Investigation not found")

    require_staff(current_user)

    db.delete(investigation)
    db.commit()

    return {"message": f"Investigation {id} deleted"}
