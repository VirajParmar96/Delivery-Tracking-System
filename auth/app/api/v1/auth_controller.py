from typing import Annotated, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasicCredentials, OAuth2PasswordRequestForm
from requests import Session

from app.database.session import get_db
from app.schemas.client_schema import ClientIn, ClientOut
from app.schemas.permission_schema import PermissionBody, PermissionOut
from app.schemas.token_schema import Token
from app.schemas.user_schema import UserIn, UserOut
from app.schemas.role_schema import RoleBody, RoleOut
from app.services.auth_service import add_permission, add_role, assign_role_permission, assign_user_roles, create_client, create_user, get_client_details, get_current_active_client, get_current_active_user, get_user_by_token, get_user_details, user_login, get_new_tokens, oauth2_scheme, logout_user
from app.utils.auth_helper import response

from fastapi.security import HTTPBasic



router = APIRouter()
security = HTTPBasic(auto_error=False)

@router.post("/users/register", tags=["Auth"])
def register_user(db: Annotated[Session, Depends(get_db)], user: UserIn) -> dict:
    """Register a new user

    Args:
        db (Annotated[Session, Depends): database instance
        user (UserIn): pydantic model containing email and password

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        user = create_user(db, user.email, user.first_name, user.last_name, user.password, user.contact_number)
        return response(200, UserOut.model_validate(user), "User registered successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    

@router.post("/auth", tags=["Auth"])
def login_user(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    creds: Annotated[Optional[HTTPBasicCredentials], Depends(security)],
    db: Annotated[Session,Depends(get_db)]) -> Token:
    """Authenticates the user and returns access token and refresh token with type

    Args:
        form_data (Annotated[OAuth2PasswordRequestForm, Depends): collects input data
        creds (Annotated[Optional[HTTPBasicCredentials], Depends): collects client input data
        db (Annotated[Session,Depends): database instance

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        Token: access token, refresh token, type of tokens
    """
    try:
        client_id = form_data.client_id or (creds.username)
        client_secret = form_data.client_secret or (creds.password)
            
        tokens = user_login(db, form_data.username, form_data.password, client_id, client_secret)
        return Token.model_validate(tokens)
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    

@router.post("/auth/refresh", tags=["Auth"])
def refresh(db: Annotated[Session, Depends(get_db)], refresh_token: str) -> Token:
    """Takes refresh token and generates new access and refresh token

    Args:
        db (Annotated[Session, Depends): database instance
        refresh_token (str): current active refresh token

    Raises:
        HTTPException: for unexpected server-side errors

    Returns:
        Token: access token, refresh token, type of tokens
    """
    try:
        tokens = get_new_tokens(db, refresh_token)
        return Token.model_validate(tokens)
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")


@router.post("/auth/access-token", tags=["Auth"])    
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    """get current access token

    Args:
        token (Annotated[str, Depends): current access token

    Returns:
        dict: access token
    """
    return {"token": token}

@router.post("/auth/logout", tags=["Auth"])
def logout(db: Annotated[Session, Depends(get_db)], 
           current_user: Annotated[UserOut, Depends(get_current_active_user)], 
           current_client: Annotated[ClientOut, Depends(get_current_active_client)],
           refresh_token: str) -> dict:
    """logout the current user, mark user and client inactive, and change token status to revoked

    Args:
        db (Annotated[Session, Depends): database instance
        current_user (Annotated[UserOut, Depends): current user data
        current_client (Annotated[ClientOut, Depends): current client data
        refresh_token (str): current refresh token

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        logout_user(db, current_user.user_id, current_client.clients_id, refresh_token)
        return response(200, None, "User logged out successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/auth/validate", tags=["Token"])
def validate(current_user: Annotated[UserOut, Depends(get_current_active_user)],
             current_client: Annotated[ClientOut, Depends(get_current_active_client)]) -> dict:
    """Check whether the current user is valid or not.
       If valid then return user details

    Args:
        current_user (Annotated[UserOut, Depends): current user data
        current_client (Annotated[ClientOut, Depends): current client data

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        result = get_user_details(current_user, current_client)
        return response(200, result, "User validation successful")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.get("/auth/validate/access_token", tags=["Token"])
def validate_by_access_token(db: Annotated[Session, Depends(get_db)], access_token: str) -> dict:
    """Check whether the access token is valid or not.
       If valid then return user details

    Args:
        db (Annotated[Session, Depends): database instance
        access_token (str): input access token

    Raises:
        HTTPException: server side exception

    Returns:
        dict: status, data, message
    """
    print(access_token)
    try:
        result = get_user_by_token(db, access_token)
        return response(200, result, "User validation successful")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.post("/clients", tags=["Client"])
def create_new_client(db: Annotated[Session, Depends(get_db)], client: ClientIn) -> dict:
    """Adds new client to the database

    Args:
        db (Annotated[Session, Depends): database instance
        client (ClientIn): pydantic model with client_name, client_secret, redirect_url

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        client = create_client(db, client.client_name, client.client_secret, client.redirect_url)
        return response(200, ClientOut.model_validate(client), "Client created successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.post("/clients/{client_id}", tags=["Client"])
def get_client(db: Annotated[Session, Depends(get_db)], client_id: uuid.UUID) -> dict:
    """Get the client details from provided client_id

    Args:
        db (Annotated[Session, Depends): database instance
        client_id (uuid.UUID): unique identity provided form the path parameter

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        client = get_client_details(db, client_id)
        return response(200, ClientOut.model_validate(client), "Client fetched successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    

@router.post("/roles", tags=["RBAC"])
def role_create(current_user: Annotated[UserOut, Depends(get_current_active_user)], 
                db: Annotated[Session, Depends(get_db)], role: RoleBody) -> dict:
    """Add new role to the database

    Args:
        current_user (Annotated[UserOut, Depends): current user details for authorization
        db (Annotated[Session, Depends): database instance
        role (RoleBody): pydantic model containing role name and description

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        result = add_role(current_user, db, role.name, role.description)
        return response(200, RoleOut.model_validate(result), "Role added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.post('/permissions', tags=["RBAC"])
def permission_create(current_user: Annotated[UserOut, Depends(get_current_active_user)],
                      db: Annotated[Session, Depends(get_db)], permission: PermissionBody) -> dict:
    """Add new permission to the database

    Args:
        current_user (Annotated[UserOut, Depends): current user details for authorization
        db (Annotated[Session, Depends): database instance
        permission (PermissionBody): pydantic model containing permission name

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        result = add_permission(current_user, db, permission.name)
        return response(200, PermissionOut.model_validate(result), "Permission added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    

@router.post("/users/{user_id}/roles", tags=["RBAC"])
def assign_role_to_user(current_user: Annotated[UserOut, Depends(get_current_active_user)], 
                        db: Annotated[Session, Depends(get_db)], 
                        user_id: uuid.UUID, 
                        role_id: uuid.UUID) -> dict:
    """assign or upgrade the role of the users

    Args:
        current_user (Annotated[UserOut, Depends): current user details for authorization
        db (Annotated[Session, Depends): database instance
        user_id (uuid.UUID): input of user_id
        role_id (uuid.UUID): input of role_id

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        result = assign_user_roles(current_user, db, user_id, role_id)
        return response(200, result, "Role assigned to user successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.post("/roles/{role_id}/permissions", tags=["RBAC"])
def assign_permission_to_role(current_user: Annotated[UserOut, Depends(get_current_active_user)], 
                        db: Annotated[Session, Depends(get_db)], 
                        role_id: uuid.UUID,
                        permission_id: int) -> dict:
    """assign or upgrade the permission of the roles

    Args:
        current_user (Annotated[UserOut, Depends): current user details for authorization
        db (Annotated[Session, Depends): database instance
        role_id (uuid.UUID): input of role_id
        permission_id (int): input of permission_id

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: status code, data, message
    """
    try:
        result = assign_role_permission(current_user, db, role_id, permission_id)
        return response(200, result, "Permission assigned to role successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    