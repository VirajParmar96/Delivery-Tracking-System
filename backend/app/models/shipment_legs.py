import uuid
from sqlalchemy import Float, ForeignKey, Integer, String, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from app.models import Order, Trip, Office

class ShipmentLeg(Base):
    __tablename__ = "shipment_legs"
    __table_args__ = {"schema": "backend"}
    
    leg_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.orders.order_id"))
    sequence: Mapped[Integer] = mapped_column(Integer)
    trip_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.trips.trip_id"))
    load_office_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"))
    unload_office_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"))
    status: Mapped[String] = mapped_column(String)
    
    order: Mapped["Order"] = relationship(back_populates="shipment_leg")
    trip: Mapped["Trip"] = relationship(back_populates="shipment_leg")
    # office: Mapped["Office"] = relationship(back_populates="shipment_leg")
    
    # Resolve ambiguity with explicit foreign keys
    load_office: Mapped["Office"] = relationship(
        "Office", 
        foreign_keys=[load_office_id], 
        back_populates="load_legs"
    )
    unload_office: Mapped["Office"] = relationship(
        "Office", 
        foreign_keys=[unload_office_id], 
        back_populates="unload_legs"
    )