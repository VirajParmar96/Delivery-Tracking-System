import base64
from datetime import datetime, timedelta, timezone
import uuid
from fastapi.security import OAuth2PasswordBearer
import jwt
from passlib.context import CryptContext

from app.core.config import get_app_config

passwd_context = CryptContext(schemes=["bcrypt"])


def get_hashed_password(password: str) -> str:
    """convert the plain password to hashed password

    Args:
        password (str): plain password

    Returns:
        str: hashed password
    """
    hash_password = passwd_context.hash(password)
    return hash_password

def validate_password(password: str, hashed_password: str) -> bool:
    """validates the plain password with hashed password,

    Args:
        password (str): plain password
        hashed_password (str): hashed password

    Returns:
        bool: true if password matches else false
    """
    return passwd_context.verify(password, hashed_password)

# def get_hashed_password(password: str) -> str:
#     return base64.b64encode(password.encode('utf-8')).decode('utf-8')

# def validate_password(password: str, hashed_password: str) -> bool:
#     return get_hashed_password(password) == hashed_password



def create_token(data: dict, expires_delta: timedelta | None = None):
    """generates a complete jwt token

    Args:
        data (dict): payload data
        expires_delta (timedelta | None, optional): expiration time. Defaults to None.

    Returns:
        _type_: encoded jwt token
    """
    to_encode = data.copy()
    # Convert any UUID values to strings automatically
    for key, value in to_encode.items():
        if isinstance(value, uuid.UUID):
            to_encode[key] = str(value)
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    
    conf = get_app_config()
    encoded_jwt = jwt.encode(to_encode, conf.secret_key, algorithm=conf.algorithm)
    print("the above line is not working")
    return encoded_jwt




def response(status: int, data: any, message: str) -> dict:
    """Pre defined response format for router

    Args:
        status (int): status code of response
        data (any): data of the response
        message (str): message of the response

    Returns:
        dict: status, data, message in custom response format
    """
    return {
        "status": status,
        "data": data,
        "message": message
    }
