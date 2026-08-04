from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import uvicorn
from Backend.database import engine, Base
from Backend.models import User
import Backend.models

from Backend.routers import (
    user,
    auth,
    vehicle,
    product,
    policy,
    claim,
    employee,
    claim_evidence,
    investigation,
    damage_assessment,
    claim_payment,
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vehicle.router)
app.include_router(product.router)
app.include_router(policy.router)
app.include_router(claim.router)
app.include_router(employee.router)
app.include_router(claim_evidence.router)
app.include_router(investigation.router)
app.include_router(damage_assessment.router)
app.include_router(claim_payment.router)

Backend.models.Base.metadata.create_all(engine)


@app.get("/")
def hello():
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    uvicorn.run("Backend.main:app", host="0.0.0.0", port=8000, reload=True)
