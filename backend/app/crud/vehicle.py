import datetime
import uuid
from requests import Session
from sqlalchemy import Select, and_, delete, update

from app.models import Vehicle


def add_vehicle(db: Session, number: str, type: str, status: str, current_location: uuid.UUID, latitude: float, longitude: float, weight_capacity_kg: float, updated_by: uuid.UUID) -> Vehicle:
    vehicle = Vehicle(number=number, type=type, status=status, current_location=current_location, latitude=latitude, longitude=longitude, weight_capacity_kg=weight_capacity_kg, updated_by=updated_by)
    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)
    
    return vehicle


def get_vehicle(db: Session, vehicle_id: uuid.UUID) -> Vehicle:
    stmt = Select(Vehicle).where(Vehicle.vehicle_id == vehicle_id)
    return db.execute(stmt).scalars().first()


def get_all_vehicle(db: Session):
    stmt = Select(Vehicle)
    return db.execute(stmt).scalars().all()


def update_vehicle(db: Session, vehicle_id: uuid.UUID, number: str, type: str, status: str, current_location: uuid.UUID, latitude: float, longitude: float, weight_capacity_kg: float, updated_at: datetime, updated_by: uuid.UUID):
    stmt = update(Vehicle).where(Vehicle.vehicle_id == vehicle_id).values(number=number, type=type, status=status, current_location=current_location, latitude=latitude, longitude=longitude, weight_capacity_kg=weight_capacity_kg, updated_at=updated_at, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    new_details = get_vehicle(db, vehicle_id)
    return new_details

def update_vehicle_status(db: Session, vehicle_id: uuid.UUID, status: str, updated_at: datetime, updated_by: uuid.UUID):
    stmt = update(Vehicle).where(Vehicle.vehicle_id == vehicle_id).values(status=status, updated_at=updated_at, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    new_details = get_vehicle(db, vehicle_id)
    return new_details

def update_vehicle_location(db: Session, vehicle_id: uuid.UUID, office_id: uuid.UUID, updated_at: datetime, updated_by: uuid.UUID):
    stmt = update(Vehicle).where(Vehicle.vehicle_id == vehicle_id).values(current_location=office_id, updated_at=updated_at, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    new_details = get_vehicle(db, vehicle_id)
    return new_details

def update_vehicle_coordinates(db: Session, vehicle_id: uuid.UUID, latitude: float, longitude: float, updated_at: datetime, updated_by: uuid.UUID):
    stmt = update(Vehicle).where(Vehicle.vehicle_id == vehicle_id).values(latitude=latitude, longitude=longitude, updated_at=updated_at, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    new_details = get_vehicle(db, vehicle_id)
    return new_details
    
def delete_vehicle(db: Session, vehicle_id: uuid.UUID):
    stmt = delete(Vehicle).where(Vehicle.vehicle_id == vehicle_id)
    db.execute(stmt)
    db.commit()