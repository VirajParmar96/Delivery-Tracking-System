import uuid
from fastapi import HTTPException
from requests import Session
from app.crud.user_crud import update_user, get_user, get_user_by_id
from app.models.users import User
from app.crud.role_crud import get_role
from app.crud.user_role_crud import add_user_role
from app.utils.auth_helper import get_hashed_password


def update_user_data(db: Session, user_id: uuid.UUID, first_name: str, last_name: str, password: str, contact_no: str) -> User:
    if not get_user_by_id(db, user_id):
        raise HTTPException(status_code=404, detail="User with this id doesn't exist")
    
    hash_password = get_hashed_password(password)
    user = update_user(db, user_id, first_name, last_name, hash_password, contact_no)
    
    return user