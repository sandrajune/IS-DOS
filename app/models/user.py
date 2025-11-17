# app/models/user.py
from sqlalchemy import Column, Integer, String, Enum, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import enum

class RoleEnum(str, enum.Enum):
    public = "public"
    ikh = "ikh"
    researcher = "researcher"
    moderator = "moderator"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.public)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    contributions = relationship("Contribution", back_populates="user")