import datetime
import uuid
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, String, types
from app.database.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import User
    from app.models import Client

class Token(Base):
    __tablename__="tokens"
    __table_args__ = {"schema": "auth"}
    
    token_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, ForeignKey("auth.users.user_id"))
    client_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, ForeignKey("auth.clients.clients_id"))
    access_token: Mapped[String] = mapped_column(String, nullable=False)
    refresh_token: Mapped[String] = mapped_column(String, nullable=False)
    expires_at = Column(DateTime)
    revoked: Mapped[Boolean] = mapped_column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    
    user: Mapped["User"] = relationship(back_populates="token")
    client: Mapped["Client"] = relationship(back_populates="token")
    