from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from Backend.database import get_db
from datetime import date
from Backend.models import User
from Backend.schemas import UserCreate, UserResponse, UserUpdate
from Backend.security import hash_password
from typing import List
from Backend.security import get_current_user, require_owner_or_admin

router = APIRouter(tags=["Users"], prefix="/users")


@router.get("/", response_model=List[UserResponse])
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users


@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password),
        role=user.role,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.put("/{id}", response_model=UserResponse)
def update_user(
    id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user_data = db.query(User).filter(User.id == id).first()

    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")

    require_owner_or_admin(current_user, user_data.id)

    update_data = user_update.model_dump(exclude_unset=True)

    if "password" in update_data:
        plain_password = update_data.pop("password")
        update_data["hashed_password"] = hash_password(plain_password)

    for field, value in update_data.items():
        setattr(user_data, field, value)

    db.commit()
    db.refresh(user_data)

    return user_data


@router.delete("/{id}")
def delete_user(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    user = db.query(User).filter(User.id == id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    require_owner_or_admin(current_user, user.id)

    db.delete(user)
    db.commit()

    return {"message": f"User {id} deleted"}
