from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Query
from requests import Session
from app.utils.auth_helper import authenticate
from app.database.session import get_db


router = APIRouter()

@router.get("/auth", tags=["Auth"])
@authenticate(allowed_roles=["admin", "manager", "driver", "customer"])
async def auth_current_user(db: Annotated[Session, Depends(get_db)],
                   access_token: str,
                #    user_info: dict = Depends(verify_token),
                   user_data = Query(None, include_in_schema=False)
                   ) -> dict:
    """validates the role and permission and generate the details of all users if authorized

    Args:
        db (Annotated[Session, Depends): database instance
        access_token (str): access token as input
        user_data (dict, optional): user data. Defaults to None.

    Raises:
        HTTPException: server side exception

    Returns:
        dict: list of all the users
    """
    # return {1:user_data["data"]["role"]}
    try:
        # users = get_all_user_details(db, user_data["data"]["role"], user_data["data"]["permission"])
        return{
            "status": 200,
            "data": {
                "user_id": user_data["data"]["user_id"],
                "client_id": user_data["data"]["client_id"],
                "first_name": user_data["data"]["user_first_name"],
                "last_name": user_data["data"]["user_last_name"],
                "role": user_data["data"]["role"],
                "permission": user_data["data"]["permission"]
                },
            "message": "Successfully accessed user's data"
        }
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")