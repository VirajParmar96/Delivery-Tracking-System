from typing import Annotated
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from requests import Session

from app.database.session import get_db
from app.schemas.office_schema import OfficeBody, OfficeOut,OfficeUpdateIn
from app.services.office_service import add_office_details, get_all_office_details, get_office_details, remove_office, update_office_details
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response
from app.utils.helpers import response


router = APIRouter()

@router.post("/offices", tags=["Office"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def add_new_office(db: Annotated[Session, Depends(get_db)],
                   office_details: OfficeBody,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        office = add_office_details(db, office_details, user_data["data"]["user_id"])
        return response(200, OfficeOut.model_validate(office), "Office added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/offices/all", tags=["Office"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def get_all_office(db: Annotated[Session, Depends(get_db)],
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        offices = get_all_office_details(db)
        return response(200, offices, "Fetched all offices successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/offices/{office_id}", tags=["Office"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def get_office_detail(db: Annotated[Session, Depends(get_db)],
                    office_id: uuid.UUID,
                    access_token: str,
                    user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        office = get_office_details(db, office_id)
        return response(200, OfficeOut.model_validate(office), "Fetched office details successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.put("/offices", tags=["Office"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def update_office_detail(db: Annotated[Session, Depends(get_db)],
                    new_details: OfficeUpdateIn,
                    access_token: str,
                    user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        new_office = update_office_details(db, new_details, user_data["data"]["user_id"])
        return response(200, OfficeOut.model_validate(new_office), "Office details updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.delete("/offices/{office_id}", tags=["Office"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def remove_office_details(db: Annotated[Session, Depends(get_db)],  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        office_id = uuid.UUID
                        ) -> dict:
    
    try:
        return remove_office(db, office_id)
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")