from sqlalchemy import Column, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from Backend.database import Base

# Example scenario: Employee X investigated Claim Y, found the customer 20% at fault, decided to approve


class Investigation(Base):
    __tablename__ = "investigations"

    id = Column(Integer, primary_key=True)

    claim_id = Column(Integer, ForeignKey("claims.id"), nullable=False)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)

    fault_percentage = Column(Numeric(5, 2), nullable=False)
    decision = Column(String, nullable=False)
    notes = Column(String, nullable=True)

    claim = relationship("Claim")
    employee = relationship("Employee")
