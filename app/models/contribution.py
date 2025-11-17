# app/models/contribution.py
from sqlalchemy import Column, Integer, JSON, ForeignKey, DateTime, Enum, String  # ADD String HERE
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import enum

class ContributionType(str, enum.Enum):
    use = "use"
    study = "study"
    image = "image"

class Contribution(Base):
    __tablename__ = "contributions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    type = Column(Enum(ContributionType))
    payload = Column(JSON, nullable=False)
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="contributions")
    moderation = relationship("ModerationQueue", uselist=False, back_populates="contribution")

class ModerationQueue(Base):
    __tablename__ = "moderation_queue"

    id = Column(Integer, primary_key=True)
    contribution_id = Column(Integer, ForeignKey("contributions.id", ondelete="CASCADE"), unique=True)
    status = Column(String, default="pending")  # Now works!
    moderator_id = Column(Integer, ForeignKey("users.id"))
    reviewed_at = Column(DateTime(timezone=True))

    contribution = relationship("Contribution", back_populates="moderation")