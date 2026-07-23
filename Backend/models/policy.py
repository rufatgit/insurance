from sqlalchemy import Column, Integer, String, ForeignKey, Date, Numeric, Enum
from sqlalchemy.orm import relationship
from Backend.database import Base
from enum import Enum as PyEnum


class PolicyStatus(str, PyEnum):
    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True)

    customer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("insurance_products.id"), nullable=False)

    policy_number = Column(String, unique=True, nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    status = Column(Enum(PolicyStatus), nullable=False, default=PolicyStatus.ACTIVE)
    premium_amount = Column(Numeric(10, 2), nullable=False)

    customer = relationship("User")
    vehicle = relationship("Vehicle")
    product = relationship("InsuranceProduct")
