import datetime
import uuid
from requests import Session
from sqlalchemy import Select, delete, update

from app.models import Office


def add_office(db: Session, latitude: float, longitude: float, address: str, city: str, state: str, postal_code: int, updated_by: uuid.UUID) -> Office:
    office = Office(latitude=latitude, longitude=longitude, address=address, city=city, state=state, postal_code=postal_code, updated_by=updated_by)
    db.add(office)
    db.commit()
    db.refresh(office)
    
    return office


def get_office(db: Session, office_id: uuid.UUID) -> Office:
    stmt = Select(Office).where(Office.office_id==office_id)
    return db.execute(stmt).scalars().first()


def get_all_office(db: Session):
    stmt = Select(Office)
    return db.execute(stmt).scalars().all()


def update_office(db: Session, office_id: uuid.UUID, latitude: float, longitude: float, address: str, city: str, state: str, postal_code: int, updated_at: datetime.datetime, updated_by: uuid.UUID):
    stmt = update(Office).where(Office.office_id==office_id).values(latitude=latitude, longitude=longitude, address=address, city=city, state=state, postal_code=postal_code, updated_at=updated_at, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    new_details = get_office(db, office_id)
    return new_details
    
    
def delete_office(db: Session, office_id: uuid.UUID):
    stmt = delete(Office).where(Office.office_id == office_id)
    db.execute(stmt)
    db.commit()
    