from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from Backend.database import Base
from zoneinfo import ZoneInfo
from datetime import datetime


class ClaimEvidence(Base):
    __tablename__ = "claim_evidence"

    id = Column(Integer, primary_key=True, index=True)
    claim_id = Column(Integer, ForeignKey("claims.id"), nullable=False)
    description = Column(String, nullable=False)
    submitted_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(ZoneInfo("Europe/Warsaw"))
    )

    claim = relationship("Claim", back_populates="evidence")
