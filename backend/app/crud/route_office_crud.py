import uuid
from requests import Session
from sqlalchemy import Select, delete, update, and_

from app.models import RouteOffice


def add_route_office(db: Session, route_id: uuid.UUID, office_id: uuid.UUID, office_sequence: int, distance_km: float) -> RouteOffice:
    route_office = RouteOffice(route_id=route_id, office_id=office_id, office_sequence=office_sequence, distance_km=distance_km)
    db.add(route_office)
    # db.commit()
    # db.refresh(route_office)
    
    return route_office


def get_route_office(db: Session, route_id: uuid.UUID, office_id: uuid.UUID) -> RouteOffice:
    stmt = Select(RouteOffice).where(and_(RouteOffice.route_id == route_id, office_id=office_id))
    return db.execute(stmt).scalars().first()


def get_all_route_office(db: Session):
    stmt = Select(RouteOffice)
    return db.execute(stmt).scalars().all()

def get_route_offices_by_route(db: Session, route_id: uuid.UUID):
    stmt = Select(RouteOffice).where(RouteOffice.route_id == route_id)
    return db.execute(stmt).scalars().all()


# def update_route_office(db: Session, route_id: uuid.UUID, office_id: uuid.UUID, office_sequence: int, distance_km: float):
#     stmt = update(RouteOffice).where(and_(RouteOffice.route_id == route_id, office_id=office_id)).values(office_sequence=office_sequence, distance_km=distance_km)
#     db.execute(stmt)
#     # db.commit()

def update_route_office(db: Session, route_id: uuid.UUID, office_id: uuid.UUID, office_sequence: int, distance_km: float):
    stmt = (
        update(RouteOffice)
        .where(
            and_(
                RouteOffice.route_id == route_id, 
                RouteOffice.office_id == office_id  # Use == here
            )
        )
        .values(
            office_sequence=office_sequence, 
            distance_km=distance_km
        )
        .returning(RouteOffice) # This allows you to get the updated object back
    )
    result = db.execute(stmt)
    return result.scalars().first() # Return the updated row
    
    
def delete_route_office(db: Session, route_id: uuid.UUID):
    stmt = delete(RouteOffice).where(RouteOffice.route_id == route_id)
    db.execute(stmt)
    db.commit()