import datetime
import uuid
from pydantic import EmailStr
from sqlalchemy import Boolean, Column, String, DateTime, types
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.session import Base
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models import Token, UserRole

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "auth"}
    # __table_args__ = {"schema": "public"}
    
    user_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    first_name: Mapped[String] = mapped_column(String, nullable=True)
    last_name: Mapped[String] = mapped_column(String, nullable=True)
    email: Mapped[EmailStr] = mapped_column(String, nullable=False, unique=True)
    password_hash: Mapped[String] = mapped_column(String, nullable=False)
    contact_number: Mapped[String] = mapped_column(String, nullable=False)
    is_active: Mapped[Boolean] = mapped_column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc)) 
    updated_at = Column(DateTime, default=datetime.datetime.now(datetime.timezone.utc))
    updated_by: Mapped[uuid.UUID] = mapped_column(types.Uuid, nullable=True)
    
    token: Mapped[List["Token"]] = relationship(back_populates="user")
    user_role: Mapped[List["UserRole"]] = relationship(back_populates="user")