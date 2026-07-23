from sqlalchemy import Column, Integer, String, ForeignKey
from Backend.database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    # Vehicle Identification Number. A VIN is a unique 17-character identifier assigned to every vehicle by the manufacturer.
    vin_number = Column(String, unique=True, nullable=False)
    # license plate number.
    registration_number = Column(String, unique=True, nullable=False)
    # current estimated market value of the vehicle
    value = Column(Integer, nullable=False)
