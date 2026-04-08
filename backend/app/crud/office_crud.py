import uuid
from pytest import Session
from sqlalchemy import Select, delete, update

from backend.app.models.offices import Office


def add_office(db: Session, latitude: float, longitude: float, address: str, city: str, postal_code: int, updated_by: uuid.UUID) -> Office:
    office = Office(latitude=latitude, longitude=longitude, address=address, city=city, postal_code=postal_code, updated_by=updated_by)
    db.add(office)
    db.commit()
    db.refresh(office)
    
    return office


def get_office(db: Session, office_id: uuid.UUID) -> Office:
    stmt = Select(Office).where(Office.office_id==office_id)
    return db.execute(stmt).scalars().first()


def update_office(db: Session, office_id: uuid.UUID, latitude: float, longitude: float, address: str, city: str, postal_code: int, updated_by: uuid.UUID):
    stmt = update(Office).where(Office.office_id==office_id).values(latitude=latitude, longitude=longitude, address=address, city=city, postal_code=postal_code, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    
def delete_office(db: Session, office_id: uuid.UUID):
    stmt = delete(Office).where(Office.office_id == office_id)
    db.execute(stmt)
    db.commit()
    