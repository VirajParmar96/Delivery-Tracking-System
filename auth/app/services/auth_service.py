import jwt
import uuid
from app.core.config import get_app_config
from app.crud.client_crud import add_client, get_client_by_id, update_client_status
from app.crud.permission_crud import create_permission, get_permission, get_permission_by_id
from app.crud.token_crud import add_tokens, get_tokens, update_revoked, update_user_token_data
from app.crud.role_crud import create_role, get_role, get_role_by_id
from app.crud.role_permission_crud import add_role_permission, get_role_and_permission, update_role_permission
from app.crud.user_crud import add_user, get_user, get_user_by_id, update_user_status
from app.crud.user_role_crud import add_user_role, get_user_and_role, update_user_role
from app.utils.auth_helper import get_hashed_password, create_token, validate_password
from app.schemas.token_schema import Token, TokenData
from app.database.session import get_db
from app.models.users import User
from app.models.clients import Client
from app.dao.user_dao import get_role_permission, get_user_role
from datetime import datetime, timedelta
from typing import Annotated
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from requests import Session
from app.models.permissions import Permission
from app.models.roles import Role




DUMMY_HASH = get_hashed_password("dummypassword")         # To prevent the timing attacks

def authenticate_user(db: Session, email: str, password: str) -> User:
    """check whether the user is valid user present in the database, with the password verification

    Args:
        db (Session): database instance
        email (str): email of the user
        password (str): plain password of the user

    Raises:
        credentials_exception: if the password doesn't match or user is invalid

    Returns:
        User: details of the user
    """
    credentials_exception = HTTPException(
                status_code=401,
                detail="Invalid username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
    user = get_user(db, email)
    if not user:
        validate_password(password, DUMMY_HASH)               # To prevent the timing attacks
        raise credentials_exception
    if not validate_password(password, user.password_hash):
        raise credentials_exception
    return user

def authenticate_client(db: Session, client_id: uuid.UUID, client_secret: str) -> Client:
    """check whether the client is valid client present in the database, with the password verification

    Args:
        db (Session): database instance
        client_id (uuid.UUID): unique id of client
        client_secret (str): plain secret of the client

    Raises:
        credentials_exception: if the password doesn't match or client is invalid

    Returns:
        Client: details of client
    """
    credentials_exception = HTTPException(
                status_code=401,
                detail="Invalid username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
    client = get_client_by_id(db, client_id)
    if not client:
        validate_password(client_secret, DUMMY_HASH)               # To prevent the timing attacks
        raise credentials_exception
    if not validate_password(client_secret, client.client_secret):
        raise credentials_exception
    return client
    
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth")

def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[Session, Depends(get_db)]) -> User:
    """decode the jwt token and extract user id from the token, then returns the user details matched by the user id

    Args:
        token (Annotated[str, Depends): jwt token
        db (Annotated[Session, Depends): database instance

    Raises:
        credentials_exception: if the token is invalid

    Returns:
        User: details of the user
    """
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        conf = get_app_config()
        payload = jwt.decode(token, conf.secret_key, algorithms=[conf.algorithm], options={"verify_aud": False})
        user_id = payload.get("sub")
        client_id = payload.get("aud")
        
        if user_id is None:
            raise credentials_exception
        token_data = TokenData(user_id=user_id, client_id=client_id)
        
    except jwt.InvalidTokenError:
        raise credentials_exception
    
    user = get_user_by_id(db, user_id=token_data.user_id)
    if user is None:
        raise credentials_exception
    return user

def get_current_active_user(current_user: Annotated[User, Depends(get_current_user)]) -> User:
    """check if the user is active from the user instance

    Args:
        current_user (Annotated[User, Depends): current user instance generated with the help of token

    Raises:
        HTTPException: if the use is inactive

    Returns:
        User: details of the user
    """
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

def get_current_client(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[Session, Depends(get_db)]) -> Client:
    """decode the jwt token and extract client id from the token, then returns the client details matched by the client id

    Args:
        token (Annotated[str, Depends): jwt token
        db (Annotated[Session, Depends): database instance

    Raises:
        credentials_exception: if the token is invalid

    Returns:
        Client: details of the client
    """
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        conf = get_app_config()
        payload = jwt.decode(token, conf.secret_key, algorithms=[conf.algorithm], options={"verify_aud": False})
        user_id = payload.get("sub")
        client_id = payload.get("aud")
        
        if user_id is None:
            raise credentials_exception
        token_data = TokenData(user_id=user_id, client_id=client_id)
        
    except jwt.InvalidTokenError:
        raise credentials_exception
    
    client = get_client_by_id(db, client_id=token_data.client_id)
    if client is None:
        raise credentials_exception
    return client

def get_current_active_client(current_client: Annotated[Client, Depends(get_current_client)]) -> Client:
    """check if the client is active from the client instance

    Args:
        current_client (Annotated[Client, Depends): current client instance generated with the help of token

    Raises:
        HTTPException: if the client is inactive

    Returns:
        Client: details of the client
    """
    if not current_client.is_active:
        raise HTTPException(status_code=400, detail="Inactive client")
    return current_client

def create_user(db: Session, email: str, first_name: str, last_name: str, password: str, contact_no: str) -> User:
    """creates new user and adds it to the database

    Args:
        db (Session): database instance
        email (str): email of the user
        first_name (str): first name of the user
        last_name (str): last name of the user
        contact_no (str): phone number of the user
        password (str): plain password of the user

    Raises:
        HTTPException: if the user already exist

    Returns:
        User: details of the user
    """
    if get_user(db, email):
        raise HTTPException(status_code=409, detail="User with same email already exist")
    
    hash_password = get_hashed_password(password)
    user = add_user(db, first_name, last_name, email, hash_password, contact_no)
    
    # assign default role to user
    default_role = get_role(db, role="customer")
    add_user_role(db, user.user_id, default_role.role_id)
    return user

def create_client(db: Session, client_name: str, client_secret: str, redirect_url:str) -> Client:
    """creates new client and adds it to the database

    Args:
        db (Session): database instance
        client_name (str): name of the client
        client_secret (str): plain secret of the client
        redirect_url (str): redirection url of the client

    Returns:
        Client: details of the client
    """
    hash_secret = get_hashed_password(client_secret)
    client = add_client(db, client_name, hash_secret, redirect_url)
    return client


def user_login(db: Session, email: str, password: str, client_id: uuid.UUID, client_secret: str) -> Token:
    """use to login the user.
       authenticate user and client,
       update the token status and add new token data,
       create access and refresh tokens,
       update user and client status to active

    Args:
        db (Session): database instance
        email (str): email of the user
        password (str): plain password of the user
        client_id (uuid.UUID): unique id of the client
        client_secret (str): plain secret of the client

    Returns:
        Token: access token, refresh token, and type of tokens
    """
    user = authenticate_user(db, email, password)
    client = authenticate_client(db, client_id, client_secret)
    
    # update the status of the token
    update_user_token_data(db, user.user_id, client.clients_id)
    
    # access environment variables
    conf = get_app_config()
    #create access token
    access_token_expires = timedelta(minutes=conf.access_expire_min)
    access_token = create_token(data={"sub": user.user_id, "aud": client.clients_id}, expires_delta=access_token_expires)
    
    # create refresh token
    refresh_token_expires = timedelta(days=conf.refresh_expire_days)
    refresh_token = create_token(data={"sub": user.user_id, "aud": client.clients_id}, expires_delta=refresh_token_expires)
    
    # add tokens to database
    refresh_expires = datetime.now() + timedelta(days=conf.refresh_expire_days)
    add_tokens(db, user.user_id, client.clients_id, access_token, refresh_token, refresh_expires)
    
    # update user status
    update_user_status(db, user.user_id, status=True)
    # update client status
    # update_client_status(db, client.clients_id, status=True)
    
    return Token(access_token=access_token, refresh_token=refresh_token, token_type="bearer")


def update_token_data(db: Session, token: str) -> bool:
    """update the data of the token to revoked

    Args:
        db (Session): database instance
        token (str): refresh token

    Raises:
        HTTPException: if token already used or expired

    Returns:
        bool: if token revoked or not
    """
    result = False
    
    if token.revoked:
        raise HTTPException(status_code=401, detail="Refresh token already used")
    elif token.expires_at < datetime.now():
        raise HTTPException(status_code=401, detail="Refresh token already expired")
    else:
        # updates revoked to true
        update_revoked(db, token)
        result = True
    
    return result

def get_new_tokens(db: Session, refresh_token: str) -> Token:
    """generates new tokens and update the old token data

    Args:
        db (Session): database instance
        refresh_token (str): input of refresh token

    Raises:
        HTTPException: if the token is invalid or missing

    Returns:
        Token: access token, refresh token, type of tokens
    """
    token = get_tokens(db, refresh_token)
    
    if token is None:
        raise HTTPException(status_code=401, detail="Invalid or missing token")
    
    # update the status of the token to revoked
    if not update_token_data(db, token):
        raise HTTPException(status_code=500, detail="Internal server error")
    
    # access environment variables
    conf = get_app_config()
    #create access token
    access_token_expires = timedelta(minutes=conf.access_expire_min)
    access_token = create_token(data={"sub": token.user_id, "aud": token.client_id}, expires_delta=access_token_expires)
    
    # create refresh token
    refresh_token_expires = timedelta(days=conf.refresh_expire_days)
    refresh_token = create_token(data={"sub": token.user_id, "aud": token.client_id}, expires_delta=refresh_token_expires)
    
    # add tokens to database
    refresh_expires = datetime.now() + timedelta(days=conf.refresh_expire_days)
    add_tokens(db, token.user_id, token.client_id, access_token, refresh_token, refresh_expires)
    
    return Token(access_token=access_token, refresh_token=refresh_token, token_type="bearer")
    
    
def logout_user(db: Session, user_id: uuid.UUID, client_id: uuid.UUID, refresh_token: str):
    """Updates the user and client status to inactive and revoke the token

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of user
        client_id (uuid.UUID): unique id of client
        refresh_token (str): refresh token passed as input

    Raises:
        HTTPException: if the token is invalid
    """
    token = get_tokens(db, refresh_token)
    
    if token is None:
        raise HTTPException(status_code=401, detail="Invalid or missing token")
    
    # update the status of the token to revoked
    update_revoked(db, token)
    
    # update user status
    update_user_status(db, user_id, status=False)
    # update client status
    # update_client_status(db, client_id, status=False)
    
    
def get_user_details(current_user: User, current_client: Client) -> dict:
    """generates the validated user details with combination of client details 

    Args:
        current_user (User): current user instance
        current_client (Client): current client instance

    Returns:
        dict: user id, client id, role, and permission
    """
    user_id = current_user.user_id
    client_id = current_client.clients_id
    role = get_user_role(current_user)
    permission = get_role_permission(current_user)
    
    return {
        "user_id": user_id,
        "client_id": client_id,
        "role": role,
        "permission": permission
    }
    
def get_token_data(token: str) -> dict:
    """decode the token and return the token data

    Args:
        token (str): access token

    Raises:
        credentials_exception: invalid credentials

    Returns:
        dict: token data
    """
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        conf = get_app_config()
        payload = jwt.decode(token, conf.secret_key, algorithms=[conf.algorithm], options={"verify_aud": False})
        user_id = payload.get("sub")
        client_id = payload.get("aud")
        
        if user_id is None:
            raise credentials_exception
        return TokenData(user_id=user_id, client_id=client_id)
        
    except jwt.InvalidTokenError:
        raise credentials_exception
    
def get_user_by_token(db: Session, access_token: str) -> dict:
    """returns the data associated to the user and client

    Args:
        db (Session): database instance
        access_token (str): input access token

    Returns:
        dict: user id, client id, role, permission
    """
    token_data = get_token_data(access_token)
    
    user = get_user_by_id(db, token_data.user_id)
    role = get_user_role(user)
    permission = get_role_permission(user)
    
    return {
        "user_id": token_data.user_id,
        "user_first_name": user.first_name,
        "user_last_name": user.last_name,
        "client_id": token_data.client_id,
        "role": role,
        "permission": permission
    }
    
    
def get_client_details(db: Session, client_id: uuid.UUID) -> Client:
    """returns client detailed instance based on client id

    Args:
        db (Session): database instance
        client_id (uuid.UUID): unique id of client

    Raises:
        HTTPException: if client id is invalid

    Returns:
        Client: client instance
    """
    client = get_client_by_id(db, client_id)
    
    if client is None:
        raise HTTPException(status_code=401, detail="Invalid client_id")
    
    return client
    
    

def add_role(user: User, db: Session, role: str, description: str) -> Role:
    """add a new role to the database,
       checks authorized user,
       add new role

    Args:
        user (User): current user instance
        db (Session): database instance
        role (str): new role to add
        description (str): description of the role

    Raises:
        HTTPException: user is not authorized or role already exist

    Returns:
        Role: role instance
    """
    user_role = get_user_role(user)
    user_permission = get_role_permission(user)
    
    if not (user_role == "admin" and user_permission == "write"):
        raise HTTPException(status_code=403, detail="You are not allowed to do this operation")
    print("this")
    
    # if role already exist
    if get_role(db, role) is not None:
        raise HTTPException(status_code=409, detail="Role is already present")
    
    added_role = create_role(db, role, description)
    
    return added_role


def add_permission(user: User, db: Session, permission: str) -> Permission:
    """add a new permission to the database,
       checks authorized user,
       add new permission

    Args:
        user (User): current user instance
        db (Session): database instance
        permission (str): new permission to add

    Raises:
        HTTPException: user is not authorized or permission already exist

    Returns:
        Permission: permission instance
    """
    user_role = get_user_role(user)
    user_permission = get_role_permission(user)
    
    if not (user_role == "admin" and user_permission == "write"):
        raise HTTPException(status_code=403, detail="You are not allowed to do this operation")
    print("this")
    
    # if permission already exist
    if get_permission(db, permission) is not None:
        raise HTTPException(status_code=409, detail="Permission is already present")
    
    added_permission = create_permission(db, permission)
    
    return added_permission


def assign_user_roles(current_user: User, db: Session, user_id: uuid.UUID, role_id: uuid.UUID) -> dict:
    """assign or update role to existing user,
       checks authorized user,
       if user already has role the update role,
       else add new role to user

    Args:
        current_user (User): current user instance
        db (Session): database instance
        user_id (uuid.UUID): unique id of user
        role_id (uuid.UUID): unique id of role

    Raises:
        HTTPException: user is not authorized or role/user not in database

    Returns:
        dict: email and new role of the user
    """
    user_role = get_user_role(current_user)
    user_permission = get_role_permission(current_user)
    
    # if current user is not admin and doesn't have permission to write
    if not (user_role == "admin" and user_permission == "write"):
        raise HTTPException(status_code=403, detail="You are not allowed to do this operation")
    
    user = get_user_by_id(db, user_id)
    # if user doesn't exist
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    role = get_role_by_id(db, role_id)
    # if role doesn't exist
    if role is None: 
        raise HTTPException(status_code=404, detail="Role not found")
    
    # get user_id and role_id from user_roles table
    user_role = get_user_and_role(db, user_id)
    
    if user_role is None:                       # if user_id doesn't exist in table
        add_user_role(db, user_id, role_id)
    else:
        update_user_role(db, user_role, role_id) # if user_id exist in table the update
        
    return {"email": user.email, "new_role": role.name}


def assign_role_permission(current_user: User, db: Session, role_id: uuid.UUID, permission_id: int) -> dict:
    """assign or update permission to existing role,
       checks authorized user,
       if user's role already has permission the update permission,
       else add new permission to user's role

    Args:
        current_user (User): current user instance
        db (Session): database instance
        role_id (uuid.UUID): unique id of role
        permission_id (int): unique if of permission

    Raises:
        HTTPException: user is not authorized or user's role/permission not in database

    Returns:
        dict: role and new permission of the user
    """
    user_role = get_user_role(current_user)
    user_permission = get_role_permission(current_user)
    
    # if current user is not admin and doesn't have permission to write
    if not (user_role == "admin" and user_permission == "write"):
        raise HTTPException(status_code=403, detail="You are not allowed to do this operation")
    
    role = get_role_by_id(db, role_id)
    # if role doesn't exist
    if role is None: 
        raise HTTPException(status_code=404, detail="Role not found")
    
    permission = get_permission_by_id(db, permission_id)
    # if permission doesn't exist
    if permission is None: 
        raise HTTPException(status_code=404, detail="Permission not found")
    
    # get role_id and permission_id from role_permissions table
    role_permission = get_role_and_permission(db, role_id)
    
    if role_permission is None:                       # if user_id doesn't exist in table
        print("this")
        add_role_permission(db, role_id, permission_id)
    else:
        update_role_permission(db, role_permission, permission_id) # if user_id exist in table the update
        
    return {"role": role.name, "new_permission": permission.name}