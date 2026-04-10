import uuid
from sqlalchemy import ForeignKey, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models import Office, Trip

class UserOffice(Base):
    __tablename__ = "user_offices"
    __table_args__ = {"schema": "backend"}
    
    user_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True)
    office_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("backend.offices.office_id"), primary_key=True)
    
    office: Mapped["Office"] = relationship(back_populates="user_office")
    # trip: Mapped[List["Trip"]] = relationship(back_populates="user_office")