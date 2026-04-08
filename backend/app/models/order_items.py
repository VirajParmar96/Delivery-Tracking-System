import uuid
from sqlalchemy import Float, ForeignKey, String, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from app.models import Order

class OrderItem(Base):
    __tablename__ = "order_items"
    __table_args__ = {"schema": "backend"}
    
    item_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.orders.order_id"))
    weight_kg: Mapped[Float] = mapped_column(Float)
    dimensions: Mapped[String] = mapped_column(String)
    description: Mapped[String] = mapped_column(String)
    
    order: Mapped["Order"] = relationship(back_populates="order_item")