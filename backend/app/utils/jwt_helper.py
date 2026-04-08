from datetime import datetime
import jwt
from datetime import timedelta, timezone
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext

from app.core.config import get_app_config

passwd_context = CryptContext(schemes=["bcrypt"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/token")

def generate_hashed_password(password: str) -> str:
    hash_password = passwd_context.hash(password)
    return hash_password

def validate_password(password: str, hashed_password: str) -> bool:
    return passwd_context.verify(password, hashed_password)


def create_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    
    conf = get_app_config()
    encoded_jwt = jwt.encode(to_encode, conf.secret_key, algorithm=conf.algorithm)
    return encoded_jwt