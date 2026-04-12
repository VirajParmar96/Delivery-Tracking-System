import datetime
import uuid
from fastapi import HTTPException
from requests import Session
from app.schemas.vehicle_schema import VehicleBody, VehicleUpdateIn
from app.dao.vehicle_dao import get_vehicle_by_number
from app.crud.vehicle import add_vehicle, delete_vehicle, get_all_vehicle, get_vehicle, update_vehicle
from app.crud.office_crud import get_office
from app.utils.helpers import response


def add_vehicle_details(db: Session, vehicle_details: VehicleBody, user_id: uuid.UUID):
    if get_vehicle_by_number(db, vehicle_details.number.upper()):
        raise HTTPException(status_code=409, detail="Vehicle with same number already exist")
    
    if not get_office(db, vehicle_details.current_location):
        raise HTTPException(status_code=404, detail="Invalid office location")
    
    vehicle = add_vehicle(db, vehicle_details.number.upper(), vehicle_details.type, vehicle_details.status, vehicle_details.current_location, vehicle_details.latitude, vehicle_details.longitude, vehicle_details.weight_capacity_kg, user_id)
    
    return vehicle


def get_all_vehicle_details(db: Session):
    vehicles = get_all_vehicle(db)
    
    details = []
    for vehicle in vehicles:
        details.append({
            "vehicle_id": vehicle.vehicle_id,
            "number": vehicle.number,
            "type": vehicle.type,
            "status": vehicle.status,
            "current_location": vehicle.current_location,
            "latitude": vehicle.latitude,
            "longitude": vehicle.longitude,
            "weight_capacity_kg": vehicle.weight_capacity_kg,
            "created_at": vehicle.created_at,
            "updated_at": vehicle.updated_at,
            "updated_by": vehicle.updated_by
        })
        
    return details


def get_vehicle_details(db: Session, vehicle_id: uuid.UUID):
    vehicle = get_vehicle(db, vehicle_id)
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="Invalid vehicle_id")
    
    return vehicle


def update_vehicle_details(db: Session, new_details: VehicleUpdateIn, user_id):
    
    
    vehicle = get_vehicle(db, new_details.vehicle_id)
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="Invalid vehicle_id")
    
    # check if the vehicle number is assigned to other vehicle or not
    vehicle_no_check = get_vehicle_by_number(db, new_details.number)
    if not vehicle_no_check:
        pass
    elif vehicle_no_check.vehicle_id != vehicle.vehicle_id:
        raise HTTPException(status_code=409, detail="Vehicle number already exist and is assigned to other vehicle")
    
    updated_at = datetime.datetime.now()
    
    new_details = update_vehicle(db, new_details.vehicle_id, new_details.number, new_details.type, new_details.status, new_details.current_location, new_details.latitude, new_details.longitude, new_details.weight_capacity_kg, updated_at, user_id)
    
    return new_details


def remove_vehicle(db: Session, vehicle_id: uuid.UUID):
    vehicle = get_vehicle(db, vehicle_id)
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="Invalid vehicle_id")
    
    
    try:
        delete_vehicle(db, vehicle_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    return response(200, None, "Vehicle removed successfully")