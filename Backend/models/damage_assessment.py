from sqlalchemy import Column, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from Backend.database import Base


class DamageAssessment(Base):
    __tablename__ = "damage_assessments"

    id = Column(Integer, primary_key=True)
    claim_id = Column(Integer, ForeignKey("claims.id"), nullable=False)

    estimated_cost = Column(Numeric(10, 2), nullable=False)  # is required
    approved_amount = Column(
        Numeric(10, 2), nullable=True
    )  # the estimate probably comes in before anyone approves it. A brand-new assessment might just have estimated_cost filled in, with approved_amount added later once someone reviews it
    repair_shop = Column(
        String, nullable=True
    )  # is optional — you might not know which shop yet, or it might not be relevant if the case gets rejected before repair.

    claim = relationship("Claim")
