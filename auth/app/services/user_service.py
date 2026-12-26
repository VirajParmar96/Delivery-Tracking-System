import uuid
from fastapi import HTTPException
from requests import Session
from app.crud.user_crud import update_user, get_user, get_user_by_id
from app.models.users import User
from app.crud.role_crud import get_role
from app.crud.user_role_crud import add_user_role
from app.utils.auth_helper import get_hashed_password


def update_user_data(db: Session, user_id: uuid.UUID, first_name: str, last_name: str, password: str, contact_no: str) -> User:
    """Updates the existing user data into the database

    Args:
        db (Session): Database instance
        user_id (uuid.UUID): UUID of the user to be updated
        first_name (str): First name of the user
        last_name (str): Last name of the user
        password (str): Password of the user
        contact_no (str): Contact number of the user

    Raises:
        HTTPException: If the user with the specified ID does not exist

    Returns:
        User: Updated user object
    """
    if not get_user_by_id(db, user_id):
        raise HTTPException(status_code=404, detail="User with this id doesn't exist")
    
    hash_password = get_hashed_password(password)
    user = update_user(db, user_id, first_name, last_name, hash_password, contact_no)
    
    return user