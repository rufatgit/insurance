from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, Date, Enum
from sqlalchemy.orm import relationship
from Backend.database import Base
from enum import Enum as PyEnum


class ClaimPaymentStatus(str, PyEnum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"


class ClaimPayment(Base):
    __tablename__ = "claim_payments"

    id = Column(Integer, primary_key=True)
    claim_id = Column(Integer, ForeignKey("claims.id"), nullable=False)

    amount = Column(Numeric(10, 2), nullable=False)
    payment_date = Column(Date, nullable=True)
    status = Column(
        Enum(ClaimPaymentStatus), nullable=False, default=ClaimPaymentStatus.PENDING
    )

    claim = relationship("Claim")
