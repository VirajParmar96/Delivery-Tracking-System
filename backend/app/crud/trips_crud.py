import datetime
import uuid
from requests import Session
from sqlalchemy import Select, delete, update

from app.models import Trip


def add_trip(db: Session, route_id: uuid.UUID, vehicle_id: uuid.UUID, departure_time: datetime, status: str, updated_by: uuid.UUID) -> Trip:
    trip = Trip(route_id=route_id, vehicle_id=vehicle_id, departure_time=departure_time, status=status, updated_by=updated_by)
    db.add(trip)
    db.commit()
    db.refresh(trip)
    
    return trip


def get_trip(db: Session, trip_id: uuid.UUID) -> Trip:
    stmt = Select(Trip).where(Trip.trip_id == trip_id)
    return db.execute(stmt).scalars().first()


def get_ongoing_trips(db: Session, vehicle_id: uuid.UUID, status: str):
    stmt = Select(Trip).where(Trip.vehicle_id == vehicle_id, Trip.status == status)
    return db.execute(stmt).scalars().all()


def get_all_trip(db: Session):
    stmt = Select(Trip)
    return db.execute(stmt).scalars().all()


def update_trip(db: Session, trip_id: uuid.UUID, route_id: uuid.UUID, vehicle_id: uuid.UUID, departure_time: datetime, status: str, updated_by: uuid.UUID):
    stmt = update(Trip).where(Trip.trip_id == trip_id).values(route_id=route_id, vehicle_id=vehicle_id, departure_time=departure_time, status=status, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    
def delete_trip(db: Session, trip_id: uuid.UUID):
    stmt = delete(Trip).where(Trip.trip_id == trip_id)
    db.execute(stmt)
    db.commit()