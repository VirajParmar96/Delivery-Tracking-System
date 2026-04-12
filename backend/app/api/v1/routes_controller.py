from typing import Annotated
import uuid

from requests import Session
from app.database.session import get_db
from fastapi import APIRouter, HTTPException, Query, Depends

from app.schemas.route_schema import RouteBody, RouteUpdateIn
from app.services.route_service import add_new_route, delete_old_route, edit_route
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response
from app.utils.helpers import response


router = APIRouter()

@router.post("/routes", tags=["Route"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def add_new_routes(db: Annotated[Session, Depends(get_db)],
                   route_details: RouteBody,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        route = add_new_route(db, route_details)
        return response(200, route, "Route added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.put("/routes", tags=["Route"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def edit_route_information(db: Annotated[Session, Depends(get_db)],
                        new_data: RouteUpdateIn,  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        ) -> dict:
    
    try:
        new_route = edit_route(db, new_data)
        return new_route
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.delete("/routes/{route_id}", tags=["Route"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def delete_route_information(db: Annotated[Session, Depends(get_db)],  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        route_id = uuid.UUID
                        ) -> dict:
    
    try:
        message = delete_old_route(db, route_id)
        return response(200, None, message)
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
    
