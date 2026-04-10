from typing import List, TYPE_CHECKING
import uuid
from app.database.session import Base
from sqlalchemy import String, types
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models import UserRole, RolePermission

class Role(Base):
    __tablename__ = "roles"
    __table_args__ = {"schema": "auth"}
    
    role_id: Mapped[uuid.UUID] = mapped_column(types.Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[String] = mapped_column(String, nullable=False)
    description: Mapped[String] = mapped_column(String)
    
    user_role: Mapped[List["UserRole"]] = relationship(back_populates="role")
    role_permission: Mapped[List["RolePermission"]] = relationship(back_populates="role")