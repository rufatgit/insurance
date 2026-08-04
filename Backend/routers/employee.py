from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from Backend.database import get_db
from Backend.models import Employee, User, UserRole
from Backend.schemas import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from typing import List
from Backend.security import hash_password
from Backend.security import get_current_user, require_staff

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("/", response_model=List[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()
    return employees


@router.post("/", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == employee.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role != UserRole.EMPLOYEE:
        raise HTTPException(status_code=400, detail="User does not have employee role")

    existing = db.query(Employee).filter(Employee.user_id == employee.user_id).first()
    if existing:
        raise HTTPException(
            status_code=400, detail="This user already has an employee profile"
        )

    new_employee = Employee(**employee.model_dump())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee


@router.put("/{id}", response_model=EmployeeResponse)
def update_employee(
    id: int,
    employee_update: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    employee_data = db.query(Employee).filter(Employee.id == id).first()

    if not employee_data:
        raise HTTPException(status_code=404, detail="Employee not found")

    require_staff(current_user)

    update_data = employee_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(employee_data, field, value)

    db.commit()
    db.refresh(employee_data)

    return employee_data


@router.delete("/{id}")
def delete_employee(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    employee_data = db.query(Employee).filter(Employee.id == id).first()

    if not employee_data:
        raise HTTPException(status_code=404, detail="Employee not found")
    require_staff(current_user)

    db.delete(employee_data)
    db.commit()

    return {"detail": "Employee deleted successfully"}
