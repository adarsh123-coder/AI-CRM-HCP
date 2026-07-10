from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.base import Base


class Interaction(Base):
    __tablename__ = "interaction"

    id = Column(Integer, primary_key=True, index=True)

    hcp_id = Column(Integer, ForeignKey("hcp.id"))

    meeting_date = Column(Date)

    meeting_date = Column(Date, nullable=False)

    meeting_time = Column(String(20))

    meeting_type = Column(String(50), nullable=False)

    topics = Column(Text)

    summary = Column(Text)

    sentiment = Column(String(30))

    materials_shared = Column(Text)

    follow_up = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    hcp = relationship("HCP")