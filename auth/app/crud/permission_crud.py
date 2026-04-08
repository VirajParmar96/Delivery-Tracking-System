import uuid
from requests import Session
from sqlalchemy import Select
from app.models.permissions import Permission

def get_permission(db: Session, permission: str) -> Permission:
    """return permission details using permission name

    Args:
        db (Session): database instance
        permission (str): name of permission

    Returns:
        Permission: details of permission
    """
    stmt = Select(Permission).where(Permission.name == permission)
    return db.execute(stmt).scalar()

def get_permission_by_id(db: Session, permission_id: uuid.UUID) -> Permission:
    """return permission details using permission id

    Args:
        db (Session): database instance
        permission_id (uuid.UUID): id of the permission

    Returns:
        Permission: details of permission
    """
    stmt = Select(Permission).where(Permission.permissions_id == permission_id)
    return db.execute(stmt).scalar()

def create_permission(db: Session, permission: str) -> Permission:
    """add new permission details to database

    Args:
        db (Session): database instance
        permission (str): permission name

    Returns:
        Permission: details of permission
    """
    stmt = Permission(name=permission)
    db.add(stmt)
    db.commit()
    db.refresh(stmt)
    
    return stmt