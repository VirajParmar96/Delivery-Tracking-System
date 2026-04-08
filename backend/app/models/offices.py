import datetime
import uuid
from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from app.models import Vehicle, UserOffice, RouteOffice, Order, ShipmentLeg

class Office(Base):
    __tablename__ = "offices"
    __table_args__ = {"schema": "backend"}
    
    office_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    latitude: Mapped[Float] = mapped_column(Float)
    longitude: Mapped[Float] = mapped_column(Float)
    address: Mapped[String] = mapped_column(String)
    city: Mapped[String] = mapped_column(String)
    state: Mapped[String] = mapped_column(String)
    postal_code: Mapped[Integer] = mapped_column(Integer)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_by: Mapped[Optional[uuid.UUID]] = mapped_column(types.Uuid)
    
    vehicle: Mapped[List["Vehicle"]] = relationship(back_populates="office")
    user_office: Mapped[List["UserOffice"]] = relationship(back_populates="office")
    route_office: Mapped[List["RouteOffice"]] = relationship(back_populates="office")
    order: Mapped[List["Order"]] = relationship(back_populates="office")
    shipment_leg: Mapped[List["ShipmentLeg"]] = relationship(back_populates="office")