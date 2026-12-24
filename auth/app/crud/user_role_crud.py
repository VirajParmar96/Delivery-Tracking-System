import uuid
from app.models.user_roles import UserRole
from requests import Session
from sqlalchemy import Select, delete


def get_user_and_role(db: Session, user_id: uuid.UUID) -> UserRole:
    """get user id and role id with the help of user id

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of the user

    Returns:
        UserRole: user_id and role_id
    """
    stmt = Select(UserRole).where(UserRole.user_id == user_id)
    return db.execute(stmt).scalar()

def add_user_role(db: Session, user_id: uuid.UUID, role_id: uuid.UUID):
    """add a new combination of user id and rol id

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of user
        role_id (uuid.UUID): unique id of role
    """
    stmt = UserRole(user_id=user_id, role_id=role_id)
    db.add(stmt)
    db.commit()
    db.refresh(stmt)
    
def update_user_role(db: Session, user_role: UserRole, role_id: uuid.UUID):
    """update the role id of the existing user

    Args:
        db (Session): database instance
        user_role (UserRole): instance of user_roles
        role_id (uuid.UUID): new role id
    """
    
    
    user_role.role_id = role_id
    db.commit()
    
    
def delete_user_role(db: Session, user_id: uuid.UUID):
    """delete the current user role

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of the user
    """
    stmt = delete(UserRole).where(UserRole.user_id == user_id)
    db.execute(stmt)
    db.commit()