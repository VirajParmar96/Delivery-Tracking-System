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
    # shipment_leg: Mapped[List["ShipmentLeg"]] = relationship(back_populates="office")
    load_legs: Mapped[List["ShipmentLeg"]] = relationship("ShipmentLeg", foreign_keys="[ShipmentLeg.load_office_id]", back_populates="load_office")
    unload_legs: Mapped[List["ShipmentLeg"]] = relationship("ShipmentLeg", foreign_keys="[ShipmentLeg.unload_office_id]", back_populates="unload_office")
    # order: Mapped[List["Order"]] = relationship(back_populates="office")
    pickup_orders: Mapped[List["Order"]] = relationship("Order", foreign_keys="[Order.initial_pickup]", back_populates="pickup_office")
    drop_orders: Mapped[List["Order"]] = relationship("Order", foreign_keys="[Order.final_drop]", back_populates="drop_office")