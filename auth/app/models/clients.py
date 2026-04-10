import datetime
import uuid
from sqlalchemy import Boolean, Column, DateTime, Integer, String, types
from app.database.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models import Token

class Client(Base):
    __tablename__ = "clients"
    __table_args__ = {"schema": "auth"}
    
    clients_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    client_name: Mapped[String] = mapped_column(String(30))
    client_secret: Mapped[String] = mapped_column(String, nullable=False)
    redirect_url: Mapped[String] = mapped_column(String, nullable=False)
    is_active: Mapped[Boolean] = mapped_column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    
    token: Mapped[List["Token"]] = relationship(back_populates="client")