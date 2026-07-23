from pydantic import BaseModel
from typing import Optional


class VehicleCreate(BaseModel):
    owner_id: int
    brand: str
    model: str
    year: int
    vin_number: str
    registration_number: str
    value: int


class VehicleUpdate(BaseModel):
    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    vin_number: Optional[str] = None
    registration_number: Optional[str] = None
    value: Optional[int] = None


class VehicleResponse(BaseModel):
    id: int
    owner_id: int
    brand: str
    model: str
    year: int
    vin_number: str
    registration_number: str
    value: int

    class Config:
        from_attributes = True
