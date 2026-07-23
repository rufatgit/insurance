from sqlalchemy import Column, Integer, String, Enum, DateTime
from Backend.database import Base
from enum import Enum as PyEnum
from zoneinfo import ZoneInfo
from datetime import datetime
from sqlalchemy.orm import relationship


class UserRole(str, PyEnum):
    CUSTOMER = "customer"
    EMPLOYEE = "employee"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    role = Column(Enum(UserRole), nullable=False)
    created_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(ZoneInfo("Europe/Warsaw"))
    )
    employee_profile = relationship("Employee", back_populates="user", uselist=False)
