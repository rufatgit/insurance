from pydantic import BaseModel
from datetime import date
from typing import Optional


class EmployeeCreate(BaseModel):
    user_id: int
    department: str
    position: str
    hire_date: date


class EmployeeUpdate(BaseModel):
    department: Optional[str] = None
    position: Optional[str] = None
    hire_date: Optional[date] = None


class EmployeeResponse(BaseModel):
    id: int
    user_id: int
    department: str
    position: str
    hire_date: date

    class Config:
        from_attributes = True
