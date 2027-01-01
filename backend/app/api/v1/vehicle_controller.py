from typing import Annotated
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from requests import Session

from app.database.session import get_db
from app.schemas.vehicle_schema import VehicleBody, VehicleOut,VehicleUpdateIn
from app.services.vehicle_service import add_vehicle_details, get_all_vehicle_details, get_vehicle_details, remove_vehicle, update_vehicle_details, change_vehicle_status, change_vehicle_location, change_vehicle_coordinates
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response
from app.utils.helpers import response


router = APIRouter()

@router.post("/vehicles", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def add_new_vehicle(db: Annotated[Session, Depends(get_db)],
                   vehicle_details: VehicleBody,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        vehicle = add_vehicle_details(db, vehicle_details, user_data["data"]["user_id"])
        return response(200, VehicleOut.model_validate(vehicle), "Vehicle added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/vehicles/all", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def get_all_vehicle(db: Annotated[Session, Depends(get_db)],
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        vehicles = get_all_vehicle_details(db)
        return response(200, vehicles, "Fetched all vehicles successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/vehicles/{vehicle_id}", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def get_vehicle_detail(db: Annotated[Session, Depends(get_db)],
                    vehicle_id: uuid.UUID,
                    access_token: str,
                    user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        vehicles = get_vehicle_details(db, vehicle_id)
        return response(200, VehicleOut.model_validate(vehicles), "Fetched vehicle successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.put("/vehicles", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def update_vehicle_detail(db: Annotated[Session, Depends(get_db)],
                    new_details: VehicleUpdateIn,
                    access_token: str,
                    user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        vehicle = update_vehicle_details(db, new_details, user_data["data"]["user_id"])
        return response(200, VehicleOut.model_validate(vehicle), "Vehicle details updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.patch("/vehicles/status/{vehicle_id}", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def update_vehicle_status(db: Annotated[Session, Depends(get_db)],
                    vehicle_id: uuid.UUID,
                    status: str,
                    access_token: str,
                    user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        vehicle = change_vehicle_status(db, vehicle_id, status, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicle status updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.patch("/vehicles/location/{vehicle_id}", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def update_vehicle_location(db: Annotated[Session, Depends(get_db)],
                    vehicle_id: uuid.UUID,
                    office_id: uuid.UUID,
                    access_token: str,
                    user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        vehicle = change_vehicle_location(db, vehicle_id, office_id, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicle office location updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")

@router.patch("/vehicles/coordinates/{vehicle_id}", tags=["Vehicle"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def update_vehicle_coordinates(db: Annotated[Session, Depends(get_db)],
                                    vehicle_id: uuid.UUID,
                                    latitude: float,
                                    longitude: float,
                                    access_token: str,
                                    user_data = Query(None, include_in_schema=False),
                                   ) -> dict:
    try:
        vehicle = change_vehicle_coordinates(db, vehicle_id, latitude, longitude, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicle coordinates updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")

@router.delete("/vehicles/{vehicle_id}", tags=["Vehicle"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def remove_vehicle_details(db: Annotated[Session, Depends(get_db)],  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        vehicle_id = uuid.UUID
                        ) -> dict:
    
    try:
        return remove_vehicle(db, vehicle_id)
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")