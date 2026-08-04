from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import Policy, User, Vehicle, InsuranceProduct
from Backend.schemas import PolicyCreate, PolicyUpdate, PolicyResponse
from Backend.security import get_current_user, require_owner_or_admin

router = APIRouter(tags=["Policies"], prefix="/policies")


@router.get("/", response_model=List[PolicyResponse])
def get_policies(db: Session = Depends(get_db)):
    return db.query(Policy).all()


@router.post("/", response_model=PolicyResponse)
def create_policy(policy: PolicyCreate, db: Session = Depends(get_db)):
    customer = db.query(User).filter(User.id == policy.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer (user) not found")

    vehicle = db.query(Vehicle).filter(Vehicle.id == policy.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    product = (
        db.query(InsuranceProduct)
        .filter(InsuranceProduct.id == policy.product_id)
        .first()
    )
    if not product:
        raise HTTPException(status_code=404, detail="Insurance product not found")

    new_policy = Policy(**policy.model_dump())

    db.add(new_policy)
    db.commit()
    db.refresh(new_policy)

    return new_policy


@router.put("/{id}", response_model=PolicyResponse)
def update_policy(
    id: int,
    policy_update: PolicyUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    policy = db.query(Policy).filter(Policy.id == id).first()

    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    require_owner_or_admin(current_user, policy.customer_id)

    update_data = policy_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(policy, field, value)

    db.commit()
    db.refresh(policy)

    return policy


@router.delete("/{id}")
def delete_policy(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    policy = db.query(Policy).filter(Policy.id == id).first()

    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    require_owner_or_admin(current_user, policy.customer_id)

    db.delete(policy)
    db.commit()

    return {"message": f"Policy {id} deleted"}
