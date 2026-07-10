from pydantic import BaseModel
from typing import Optional


class HCPCreate(BaseModel):
    doctor_name: str
    hospital: Optional[str] = None
    specialization: Optional[str] = None


class HCPResponse(HCPCreate):
    id: int

    class Config:
        from_attributes = True