# app/models/plant.py
from sqlalchemy import Column, Integer, String, Text, JSON, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.core.database import Base

class Plant(Base):
    __tablename__ = "plants"

    id = Column(Integer, primary_key=True, index=True)
    scientific_name = Column(String, unique=True, index=True, nullable=False)
    family = Column(String)
    genus = Column(String)
    common_names = Column(JSON, default=dict)
    description = Column(Text)

    images = relationship("PlantImage", back_populates="plant")
    uses = relationship("TraditionalUse", back_populates="plant")
   

class PlantImage(Base):
    __tablename__ = "plant_images"

    id = Column(Integer, primary_key=True)
    plant_id = Column(Integer, ForeignKey("plants.id", ondelete="CASCADE"))
    url = Column(String, nullable=False)
    is_verified = Column(Boolean, default=False)
    uploaded_by = Column(Integer, ForeignKey("users.id"))

    plant = relationship("Plant", back_populates="images")