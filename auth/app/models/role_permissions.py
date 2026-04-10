import uuid
from app.database.session import Base
from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Role, Permission

class RolePermission(Base):
    __tablename__ = "role_permissions"
    __table_args__ = {"schema": "auth"}
    
    role_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("auth.roles.role_id"), primary_key=True)
    permissions_id: Mapped[Integer] = mapped_column(ForeignKey("auth.permissions.permissions_id"), primary_key=True)
    
    role: Mapped["Role"] = relationship(back_populates="role_permission")
    permission: Mapped["Permission"] = relationship(back_populates="role_permission")