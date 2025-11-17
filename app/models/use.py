# app/models/use.py
from sqlalchemy import Column, Integer, Text, JSON, ForeignKey, Enum, String  # ADD String HERE
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class UseStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class TraditionalUse(Base):
    __tablename__ = "traditional_uses"

    id = Column(Integer, primary_key=True)
    plant_id = Column(Integer, ForeignKey("plants.id", ondelete="CASCADE"))
    use_description = Column(Text, nullable=False)
    preparation = Column(JSON, default=dict)
    dosage = Column(JSON, default=dict)
    culture_id = Column(Integer, ForeignKey("cultures.id"))
    contributor_id = Column(Integer, ForeignKey("users.id"))
    status = Column(Enum(UseStatus), default=UseStatus.pending)

    plant = relationship("Plant", back_populates="uses")
    warnings = relationship("SafetyWarning", back_populates="use")

class SafetyWarning(Base):
    __tablename__ = "safety_warnings"

    id = Column(Integer, primary_key=True)
    use_id = Column(Integer, ForeignKey("traditional_uses.id", ondelete="CASCADE"))
    warning = Column(Text, nullable=False)
    severity = Column(String, default="medium")  # Now works!

    use = relationship("TraditionalUse", back_populates="warnings")

class Culture(Base):
    __tablename__ = "cultures"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    region = Column(String)
    language = Column(String)