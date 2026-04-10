from app.database.session import Base
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models import RolePermission

class Permission(Base):
    __tablename__ = "permissions"
    __table_args__ = {"schema": "auth"}
    
    permissions_id: Mapped[Integer] = mapped_column(Integer, primary_key=True)
    name: Mapped[String] = mapped_column(String, nullable=False)
    
    role_permission: Mapped[List["RolePermission"]] = relationship(back_populates="permission")