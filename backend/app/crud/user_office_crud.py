import uuid
from requests import Session
from sqlalchemy import Select, and_, delete, update

from app.models import UserOffice


def add_user_office(db: Session, user_id: uuid.UUID, office_id: uuid.UUID) -> UserOffice:
    user_office = UserOffice(user_id=user_id, office_id=office_id)
    db.add(user_office)
    db.commit()
    db.refresh(user_office)
    
    return user_office


def get_user_office(db: Session, user_id: uuid.UUID, office_id: uuid.UUID) -> UserOffice:
    stmt = Select(UserOffice).where(and_(UserOffice.user_id == user_id, UserOffice.office_id == office_id))
    return db.execute(stmt).scalars().first()


def get_all_user_office(db: Session):
    stmt = Select(UserOffice)
    return db.execute(stmt).scalars().all()


def update_user_office(db: Session, user_id: uuid.UUID, office_id: uuid.UUID):
    stmt = update(UserOffice).where(UserOffice.user_id == user_id).values(office_id=office_id)
    db.execute(stmt)
    db.commit()
    
    
def delete_user_office(db: Session, user_id: uuid.UUID, office_id: uuid.UUID):
    stmt = delete(UserOffice).where(and_(UserOffice.user_id == user_id, UserOffice.office_id == office_id))
    db.execute(stmt)
    db.commit()