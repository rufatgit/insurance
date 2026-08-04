from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import DamageAssessment, Claim
from Backend.schemas import (
    DamageAssessmentCreate,
    DamageAssessmentUpdate,
    DamageAssessmentResponse,
)
from Backend.security import get_current_user, require_staff
from Backend.models import User

router = APIRouter(prefix="/damage-assessments", tags=["Damage Assessments"])


@router.get("/", response_model=List[DamageAssessmentResponse])
def get_damage_assessments(db: Session = Depends(get_db)):
    return db.query(DamageAssessment).all()


@router.post("/", response_model=DamageAssessmentResponse)
def create_damage_assessment(
    assessment: DamageAssessmentCreate, db: Session = Depends(get_db)
):
    claim = db.query(Claim).filter(Claim.id == assessment.claim_id).first()
    if not claim:
        raise HTTPException(status_code=404, detail="Claim not found")

    new_assessment = DamageAssessment(**assessment.model_dump())

    db.add(new_assessment)
    db.commit()
    db.refresh(new_assessment)

    return new_assessment


@router.put("/{id}", response_model=DamageAssessmentResponse)
def update_damage_assessment(
    id: int,
    assessment_update: DamageAssessmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = db.query(DamageAssessment).filter(DamageAssessment.id == id).first()

    if not assessment:
        raise HTTPException(status_code=404, detail="Damage assessment not found")
    require_staff(current_user)

    update_data = assessment_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(assessment, field, value)

    db.commit()
    db.refresh(assessment)

    return assessment


@router.delete("/{id}")
def delete_damage_assessment(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assessment = db.query(DamageAssessment).filter(DamageAssessment.id == id).first()

    if not assessment:
        raise HTTPException(status_code=404, detail="Damage assessment not found")
    require_staff(current_user)

    db.delete(assessment)
    db.commit()

    return {"message": f"Damage assessment {id} deleted"}
