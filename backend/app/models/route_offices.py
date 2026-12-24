import uuid
from sqlalchemy import Float, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Route, Office

class RouteOffice(Base):
    __tablename__ = "route_offices"
    __table_args__ = {"schema": "backend"}
    
    route_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.routes.route_id"), primary_key=True)
    office_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"), primary_key=True)
    office_sequence: Mapped[Integer] = mapped_column(Integer, primary_key=True)
    distance_km: Mapped[Float] = mapped_column(Float)
    
    route: Mapped["Route"] = relationship(back_populates="route_office")
    office: Mapped["Office"] = relationship(back_populates="route_office")