from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.base import Base


class HCP(Base):
    __tablename__ = "hcp"

    id = Column(Integer, primary_key=True, index=True)

    doctor_name = Column(String(100), nullable=False)

    hospital = Column(String(150))

    specialization = Column(String(100))

    created_at = Column(DateTime(timezone=True), server_default=func.now())