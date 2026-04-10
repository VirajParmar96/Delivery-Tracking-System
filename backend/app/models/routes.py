import uuid
from sqlalchemy import String, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models import RouteOffice

class Route(Base):
    __tablename__ = "routes"
    __table_args__ = {"schema": "backend"}
    
    route_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[String] = mapped_column(String)
    
    route_office: Mapped[List["RouteOffice"]] = relationship(back_populates="route")
    
    
    