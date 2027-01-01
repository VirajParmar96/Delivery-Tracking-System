import uuid
from fastapi import APIRouter, Depends,  HTTPException, Query
from requests import Session
from typing import Annotated

# from app.schemas.employee_schema import EmployeeIn, EmployeeUpdateIn
from app.database.session import get_db
from app.services.driver_service import show_driver_vehicle, change_driver_vehicle_status, change_driver_vehicle_location, change_driver_vehicle_coordinates, get_driver_route
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response
from app.utils.helpers import response


router = APIRouter()

@router.get("/driver/vehicles", tags=["Driver"])
@authenticate(allowed_roles=["driver"])
@log_args_and_response
async def get_driver_vehicles(db: Annotated[Session, Depends(get_db)],
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    """Get the the vehicle information assigned to the driver

    Args:
        db (Annotated[Session, Depends): Database instance
        access_token (str): access token of driver for authentication and authorization
        user_data (_type_, optional): driver data. Defaults to Query(None, include_in_schema=False).

    Raises:
        HTTPException: unexpected error

    Returns:
        dict: vehicle information
    """
    try:
        vehicle = show_driver_vehicle(db, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicles retrieved successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.put("/driver/vehicle/status/{vehicle_id}", tags=["Driver"])
@authenticate(allowed_roles=["driver"])
@log_args_and_response
async def update_driver_vehicle_status(db: Annotated[Session, Depends(get_db)],
                   vehicle_id: uuid.UUID,
                   status: str,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    """Update the status of the vehicle assigned to the driver

    Args:
        db (Annotated[Session, Depends): Database instance
        vehicle_id (uuid.UUID): ID of the vehicle to update
        status (str): New status for the vehicle
        access_token (str): Access token of driver for authentication and authorization
        user_data (_type_, optional): Driver data. Defaults to Query(None, include_in_schema=False).

    Raises:
        HTTPException: Unexpected error

    Returns:
        dict: Updated vehicle information
    """
    try:
        vehicle = change_driver_vehicle_status(db, vehicle_id, status, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicle status updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.put("/driver/vehicle/location/{vehicle_id}", tags=["Driver"])
@authenticate(allowed_roles=["driver"])
@log_args_and_response
async def update_driver_vehicle_location(db: Annotated[Session, Depends(get_db)],
                   vehicle_id: uuid.UUID,
                   office_id: uuid.UUID,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    """Update the Office_id location of the vehicle assigned to the driver

    Args:
        db (Annotated[Session, Depends): Database instance
        vehicle_id (uuid.UUID): ID of the vehicle to update
        office_id (uuid.UUID): Id of the office to update
        access_token (str): Access token of driver for authentication and authorization
        user_data (_type_, optional): Driver data. Defaults to Query(None, include_in_schema=False).

    Raises:
        HTTPException: Unexpected error

    Returns:
        dict: Updated vehicle information
    """
    try:
        vehicle = change_driver_vehicle_location(db, vehicle_id, office_id, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicle office location updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.put("/driver/vehicle/coordinates/{vehicle_id}", tags=["Driver"])
@authenticate(allowed_roles=["driver"])
@log_args_and_response
async def update_driver_vehicle_coordinates(db: Annotated[Session, Depends(get_db)],
                   vehicle_id: uuid.UUID,
                   latitude: float,
                   longitude: float,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    """Update latitude and longitude of the vehicle assigned to the driver

    Args:
        db (Annotated[Session, Depends): Database instance
        vehicle_id (uuid.UUID): ID of the vehicle to update
        latitude (float): Latitude of the vehicle to update
        longitude (float): Longitude of the vehicle to update
        access_token (str): Access token of driver for authentication and authorization
        user_data (_type_, optional): Driver data. Defaults to Query(None, include_in_schema=False).

    Raises:
        HTTPException: Unexpected error

    Returns:
        dict: Updated vehicle information
    """
    try:
        vehicle = change_driver_vehicle_coordinates(db, vehicle_id, latitude, longitude, user_data["data"]["user_id"])
        return response(200, vehicle, "Vehicle coordinates updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.get("/driver/route", tags=["Driver"])
@authenticate(allowed_roles=["driver"])
@log_args_and_response
async def show_driver_route(db: Annotated[Session, Depends(get_db)],
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    """Show the current trip details to the driver including vehicle and route information

    Args:
        db (Annotated[Session, Depends): Database instance
        access_token (str): Access token of driver for authentication and authorization
        user_data (_type_, optional): Driver data. Defaults to Query(None, include_in_schema=False).

    Raises:
        HTTPException: Unexpected error 

    Returns:
        dict: Current trip details including vehicle and route information
    """
    try:
        route_info = get_driver_route(db, user_data["data"]["user_id"])
        return response(200, route_info, "Driver route retrieved successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")