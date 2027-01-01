import uuid
from fastapi import HTTPException
from requests import Session
from app.dao.vehicle_dao import get_vehicle_by_driver_id
from app.crud.routes_crud import get_route
from app.crud.route_office_crud import get_route_offices_by_route
from app.crud.trips_crud import get_ongoing_trips
from app.crud.user_vehicle import get_user_vehicle, get_user_vehicle_by_user_id
from app.crud.vehicle import get_vehicle
from app.services.vehicle_service import change_vehicle_status, change_vehicle_location, change_vehicle_coordinates


def show_driver_vehicle(db: Session, user_id: uuid.UUID) -> dict:
    # vehicle = get_vehicle_by_driver_id(db, user_id)
    vehicle_ids = get_user_vehicle_by_user_id(db, user_id)
    
    ids = [vehicle_id.vehicle_id for vehicle_id in vehicle_ids]
    if not ids:
        raise HTTPException(status_code=404, detail="No vehicle assigned to this driver")
    
    vehicles = []
    for vehicle_id in ids:
        vehicle = get_vehicle(db, vehicle_id)
        if vehicle:
            vehicles.append({
                "vehicle_id": vehicle.vehicle_id,
                "number": vehicle.number,
                "type": vehicle.type,
                "status": vehicle.status,
                "current_location": vehicle.current_location,
                "latitude": vehicle.latitude,
                "longitude": vehicle.longitude,
                "weight_capacity_kg": vehicle.weight_capacity_kg
            })
    return {"vehicles": vehicles}

def change_driver_vehicle_status(db: Session, vehicle_id: uuid.UUID, status: str, user_id: uuid.UUID) -> dict:
    if not get_user_vehicle(db, user_id, vehicle_id):
        raise HTTPException(status_code=403, detail="Driver is not assigned to this vehicle")
    
    updated_vehicle = change_vehicle_status(db, vehicle_id, status, user_id)
    
    return {"vehicle_id": updated_vehicle.vehicle_id, "status": updated_vehicle.status}

def change_driver_vehicle_location(db: Session, vehicle_id: uuid.UUID, office_id: uuid.UUID, user_id: uuid.UUID) -> dict:
    if not get_user_vehicle(db, user_id, vehicle_id):
        raise HTTPException(status_code=403, detail="Driver is not assigned to this vehicle")
    
    updated_vehicle = change_vehicle_location(db, vehicle_id, office_id, user_id)
    
    return {"vehicle_id": updated_vehicle.vehicle_id, "current_location": updated_vehicle.current_location}

def change_driver_vehicle_coordinates(db: Session, vehicle_id: uuid.UUID, latitude: float, longitude: float, user_id: uuid.UUID) -> dict:
    if not get_user_vehicle(db, user_id, vehicle_id):
        raise HTTPException(status_code=403, detail="Driver is not assigned to this vehicle")
    
    updated_vehicle = change_vehicle_coordinates(db, vehicle_id, latitude, longitude, user_id)
    
    return {"vehicle_id": updated_vehicle.vehicle_id, "latitude": updated_vehicle.latitude, "longitude": updated_vehicle.longitude}

def get_driver_route(db: Session, user_id: uuid.UUID) -> dict:
    vehicle = get_vehicle_by_driver_id(db, user_id)
    
    if not vehicle:
        raise HTTPException(status_code=404, detail="No vehicle assigned to this driver")
    
    if vehicle.status not in ["in transit", "assigned"]:
        raise HTTPException(status_code=400, detail="Driver's vehicle is not currently assigned for delivery")
    
    trip_status = vehicle.status
    if vehicle.status == "in transit":
        trip_status = "on going"
    
    trip = get_ongoing_trips(db, vehicle.vehicle_id, trip_status)
    route = get_route(db, trip.route_id)
    route_offices = get_route_offices_by_route(db, route.route_id)
    
    return {
        "trip_id": trip.trip_id,
        "vehicle_id": vehicle.vehicle_id,
        "vehicle_number": vehicle.number,
        "departure_time": trip.departure_time,
        "trip_status": trip.status,
        "route_id": route.route_id,
        "route_name": route.name,
        "route_offices": [
            {
                "office_id": ro.office_id,
                "office_sequence": ro.office_sequence,
                "distance_km": ro.distance_km
            } for ro in route_offices
        ]
    }
    
    