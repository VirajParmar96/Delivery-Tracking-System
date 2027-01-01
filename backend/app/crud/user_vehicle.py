import uuid
from requests import Session
from sqlalchemy import Select, and_, delete, update

from app.models import UserVehicle


def add_user_vehicle(db: Session, user_id: uuid.UUID, vehicle_id: uuid.UUID) -> UserVehicle:
    user_vehicle = UserVehicle(user_id=user_id, vehicle_id=vehicle_id)
    db.add(user_vehicle)
    db.commit()
    db.refresh(user_vehicle)
    
    return user_vehicle


def get_user_vehicle(db: Session, user_id: uuid.UUID, vehicle_id: uuid.UUID) -> UserVehicle:
    stmt = Select(UserVehicle).where(and_(UserVehicle.user_id == user_id, UserVehicle.vehicle_id == vehicle_id))
    return db.execute(stmt).scalars().first()


def get_user_vehicle_by_user_id(db: Session, user_id: uuid.UUID) -> UserVehicle:
    stmt = Select(UserVehicle).where(UserVehicle.user_id == user_id)
    return db.execute(stmt).scalars().all()


def get_all_user_vehicle(db: Session):
    stmt = Select(UserVehicle)
    return db.execute(stmt).scalars().all()


def update_user_vehicle(db: Session, user_id: uuid.UUID, vehicle_id: uuid.UUID):
    stmt = update(UserVehicle).where(UserVehicle.user_id == user_id).values(vehicle_id=vehicle_id)
    db.execute(stmt)
    db.commit()
    
    
def delete_user_vehicle(db: Session, user_id: uuid.UUID, vehicle_id: uuid.UUID):
    stmt = delete(UserVehicle).where(and_(UserVehicle.user_id == user_id, UserVehicle.vehicle_id == vehicle_id))
    db.execute(stmt)
    db.commit()