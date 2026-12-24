import datetime
import uuid
from sqlalchemy import Column, Float, ForeignKey, String, DateTime, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from app.models import Office, UserVehicle, Trip

class Vehicle(Base):
    __tablename__ = "vehicles"
    __table_args__ = {"schema": "backend"}
    
    vehicle_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    number: Mapped[String] = mapped_column(String)
    type: Mapped[String] = mapped_column(String)
    status: Mapped[String] = mapped_column(String, default="available")
    current_location:  Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"))
    latitude: Mapped[Float] = mapped_column(Float)
    longitude: Mapped[Float] = mapped_column(Float)
    weight_capacity_kg: Mapped[Optional[Float]] = mapped_column(Float)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_by: Mapped[Optional[uuid.UUID]] = mapped_column(types.Uuid)
    
    office: Mapped["Office"] = relationship(back_populates="vehicle")
    user_vehicle: Mapped["UserVehicle"] = relationship(back_populates="vehicle")
    trip: Mapped[List["Trip"]] = relationship(back_populates="vehicle")