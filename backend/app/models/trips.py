import datetime
import uuid
from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from app.models import Vehicle, UserOffice, ShipmentLeg

class Trip(Base):
    __tablename__ = "trips"
    __table_args__ = {"schema": "backend"}
    
    trip_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    route_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.routes.route_id"))
    vehicle_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.vehicles.vehicle_id"))
    departure_time = Column(DateTime)
    status: Mapped[String] = mapped_column(String, default="scheduled")
    updated_by: Mapped[Optional[uuid.UUID]] = mapped_column(types.Uuid)
    
    vehicle: Mapped[List["Vehicle"]] = relationship(back_populates="trip")
    user_office: Mapped[List["UserOffice"]] = relationship(back_populates="trip")
    shipment_leg: Mapped[List["ShipmentLeg"]] = relationship(back_populates="trip")