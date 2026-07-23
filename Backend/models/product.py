from sqlalchemy import Column, Integer, String, Numeric
from Backend.database import Base


class InsuranceProduct(Base):
    __tablename__ = "insurance_products"

    id = Column(Integer, primary_key=True)

    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    base_price = Column(Numeric(10, 2), nullable=False)
    coverage_limit = Column(Numeric(12, 2), nullable=False)
