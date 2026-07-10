from datetime import date
from typing import Optional

from pydantic import BaseModel


class InteractionCreate(BaseModel):
    hcp_id: int

    meeting_date: date

    meeting_time: Optional[str] = None

    meeting_type: str

    topics: Optional[str] = None

    summary: Optional[str] = None

    sentiment: Optional[str] = None

    materials_shared: Optional[str] = None

    follow_up: Optional[str] = None


class InteractionResponse(InteractionCreate):
    id: int

    class Config:
        from_attributes = True