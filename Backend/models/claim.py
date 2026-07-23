from sqlalchemy import Column, Integer, String, ForeignKey, Date, Enum
from sqlalchemy.orm import relationship
from Backend.database import Base
from enum import Enum as PyEnum


class ClaimStatus(str, PyEnum):
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    PAID = "paid"


class Claim(Base):
    __tablename__ = "claims"

    id = Column(Integer, primary_key=True)

    policy_id = Column(Integer, ForeignKey("policies.id"), nullable=False)
    customer_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    accident_date = Column(Date, nullable=False)
    location = Column(String, nullable=False)
    description = Column(String, nullable=True)

    status = Column(Enum(ClaimStatus), nullable=False, default=ClaimStatus.SUBMITTED)

    policy = relationship("Policy")
    customer = relationship("User")
    evidence = relationship("ClaimEvidence", back_populates="claim")
