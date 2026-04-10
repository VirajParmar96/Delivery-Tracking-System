import uuid
from sqlalchemy import ForeignKey
from app.database.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import User, Role

class UserRole(Base):
    __tablename__="user_roles"
    __table_args__ = {"schema": "auth"}
    
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("auth.users.user_id"), primary_key=True)
    role_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("auth.roles.role_id"), primary_key=True)
    
    user: Mapped["User"] = relationship(back_populates="user_role")
    role: Mapped["Role"] = relationship(back_populates="user_role")