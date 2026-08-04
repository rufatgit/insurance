from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from Backend.database import get_db
from Backend.models import Vehicle, User
from Backend.schemas import VehicleCreate, VehicleUpdate, VehicleResponse
from Backend.security import get_current_user, require_owner_or_admin
from Backend.models import User

router = APIRouter(tags=["Vehicles"], prefix="/vehicles")


@router.get("/", response_model=List[VehicleResponse])
def get_vehicles(db: Session = Depends(get_db)):
    return db.query(Vehicle).all()


@router.post("/", response_model=VehicleResponse)
def create_vehicle(vehicle: VehicleCreate, db: Session = Depends(get_db)):
    owner = db.query(User).filter(User.id == vehicle.owner_id).first()
    if not owner:
        raise HTTPException(status_code=404, detail="Owner (user) not found")

    new_vehicle = Vehicle(**vehicle.model_dump())

    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)

    return new_vehicle


@router.put("/{id}", response_model=VehicleResponse)
def update_vehicle(
    id: int,
    vehicle_update: VehicleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()

    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    require_owner_or_admin(current_user, vehicle.owner_id)

    update_data = vehicle_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(vehicle, field, value)

    db.commit()
    db.refresh(vehicle)

    return vehicle


@router.delete("/{id}")
def delete_vehicle(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    vehicle = db.query(Vehicle).filter(Vehicle.id == id).first()

    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    require_owner_or_admin(current_user, vehicle.owner_id)

    db.delete(vehicle)
    db.commit()

    return {"message": f"Vehicle {id} deleted"}
