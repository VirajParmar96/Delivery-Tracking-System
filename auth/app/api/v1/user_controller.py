from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasic
from requests import Session

from app.database.session import get_db
from app.utils.helper import response
from app.services.user_service import update_user_data
from app.schemas.user_schema import UserUpdateIn, UserUpdateOut


router = APIRouter()
security = HTTPBasic(auto_error=False)


@router.put("/users/edit", tags=["User"])
def update_user_details(db: Annotated[Session, Depends(get_db)], user: UserUpdateIn) -> dict:
    """Edit details of the existing user

    Args:
        db (Annotated[Session, Depends): Database instance
        user (UserUpdateIn): New details of the user to be updated

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: Updated user details
    """
    try:
        new_user = update_user_data(db, user.user_id, user.first_name, user.last_name, user.password, user.contact_number)
        return response(200, UserUpdateOut.model_validate(new_user), "User updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")