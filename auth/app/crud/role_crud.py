import uuid
from requests import Session
from app.models import Role
from sqlalchemy import Select


def get_role(db: Session, role: str) -> Role:
    """return role details using role name

    Args:
        db (Session): database instance
        role (str): name of the role

    Returns:
        Role: details of the role
    """
    stmt = Select(Role).where(Role.name == role)
    return db.execute(stmt).scalar()

def get_role_by_id(db: Session, role_id: uuid.UUID) -> Role:
    """return role details using role id

    Args:
        db (Session): database instance
        role_id (uuid.UUID): unique id of the role

    Returns:
        Role: details of the role
    """
    stmt = Select(Role).where(Role.role_id == role_id)
    return db.execute(stmt).scalar()

def create_role(db: Session, role: str, description: str) -> Role:
    """Add a new role to the database

    Args:
        db (Session): database instance
        role (str): name of the role
        description (str): description of the role

    Returns:
        Role: details of the role
    """
    stmt = Role(name=role, description=description)
    db.add(stmt)
    db.commit()
    db.refresh(stmt)
    
    return stmt