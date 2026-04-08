import uuid
from requests import Session
from sqlalchemy import Select

from app.models.role_permissions import RolePermission


def get_role_and_permission(db: Session, role_id: uuid.UUID) -> RolePermission:
    """return the role and permission IDs based on the role ID

    Args:
        db (Session): database instance
        role_id (uuid.UUID): unique id of the role

    Returns:
        RolePermission: role id and permission id
    """
    stmt = Select(RolePermission).where(RolePermission.role_id == role_id)
    return db.execute(stmt).scalar()

def add_role_permission(db: Session, role_id: uuid.UUID, permission_id: int):
    """add new role and permission id combination

    Args:
        db (Session): database instance
        role_id (uuid.UUID): unique id of the role
        permission_id (int): unique id of the permission
    """
    stmt = RolePermission(role_id=role_id, permission_id=permission_id)
    db.execute(stmt)
    db.commit()
    db.refresh(stmt)
    
def update_role_permission(db: Session, role_permission: RolePermission, permission_id: int):
    """update the permission id to the existing role

    Args:
        db (Session): database instance
        role_permission (RolePermission): instance of RolePermission
        permission_id (int): new permission id
    """
    role_permission.permissions_id = permission_id
    db.commit()