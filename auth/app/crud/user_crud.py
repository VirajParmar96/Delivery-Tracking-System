import uuid
from requests import Session
from sqlalchemy import Select, and_, update
from app.models import User


def add_user(db: Session, first_name: str, last_name: str, email: str, hash_password: str, contact_no: str) -> User:
    """add new user to the database

    Args:
        db (Session): database instance
        email (str): email of new user
        contact_no (str): phone number of the user
        hash_password (str): hashed password of the new user

    Returns:
        User: details of the user
    """
    user = User(first_name=first_name, last_name=last_name, email=email, password_hash=hash_password, contact_number=contact_no)
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user


def get_user(db: Session, email: str) -> User:
    """return the details of the user by email

    Args:
        db (Session): database instance
        email (str): email of the user

    Returns:
        User: details of the user
    """
    stmt = Select(User).where(User.email==email)
    return db.execute(stmt).scalars().first()


def get_user_by_id(db: Session, user_id: uuid.UUID) -> User:
    """return the details of the user by id

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of the user

    Returns:
        User: details of the user
    """
    stmt = Select(User).where(User.user_id==user_id)
    return db.execute(stmt).scalars().first()


def update_user(db, user_id, first_name, last_name, password_hash, contact_number) -> User:
    stmt = update(User).where(User.user_id==user_id).values(first_name=first_name, last_name=last_name, password_hash=password_hash, contact_number=contact_number, updated_by=user_id)
    db.execute(stmt)
    db.commit()
    
    user = get_user_by_id(db, user_id)
    
    return user



def update_user_status(db: Session, user_id: uuid.UUID, status: bool):
    """update the active status of the user

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of the user
        status (bool): is active status of the user
    """
    stmt = update(User).where(User.user_id==user_id).values(is_active=status)
    db.execute(stmt)
    db.commit()

