from requests import Session
from sqlalchemy import Select

from app.models.vehicles import Vehicle


def get_vehicle_by_number(db: Session, number: str) -> Vehicle:
    stmt = Select(Vehicle).where(Vehicle.number == number)
    return db.execute(stmt).scalars().first()

def get_vehicle_by_driver_id(db: Session, driver_id: str) -> Vehicle:
    stmt = Select(Vehicle).where(Vehicle.user_id == driver_id)
    return db.execute(stmt).scalars().first()