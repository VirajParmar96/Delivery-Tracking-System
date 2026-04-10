import datetime
import uuid
from sqlalchemy import Column, DateTime, ForeignKey, String, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from app.models import OrderItem, Office, ShipmentLeg

class Order(Base):
    __tablename__ = "orders"
    __table_args__ = {"schema": "backend"}
    
    order_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(types.Uuid)
    status: Mapped[String] = mapped_column(String, default="pending")
    initial_pickup: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"))
    final_drop: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"))
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_by: Mapped[Optional[uuid.UUID]] = mapped_column(types.Uuid)
    
    # office: Mapped["Office"] = relationship(back_populates="order")
    pickup_office: Mapped["Office"] = relationship(
        "Office", 
        foreign_keys=[initial_pickup], 
        back_populates="pickup_orders"
    )
    drop_office: Mapped["Office"] = relationship(
        "Office", 
        foreign_keys=[final_drop], 
        back_populates="drop_orders"
    )
    order_item: Mapped["OrderItem"] = relationship(back_populates="order")
    shipment_leg: Mapped[List["ShipmentLeg"]] = relationship(back_populates="order")