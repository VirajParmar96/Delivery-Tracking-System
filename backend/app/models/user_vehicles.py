import datetime
import uuid
from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models import Vehicle

class UserVehicle(Base):
    __tablename__ = "user_vehicles"
    __table_args__ = {"schema": "backend"}
    
    user_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True)
    vehicle_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.vehicles.vehicle_id"), primary_key=True)
    
    vehicle: Mapped[List["Vehicle"]] = relationship(back_populates="user_vehicle")