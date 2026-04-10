import uuid
from requests import Session
from sqlalchemy import Select, delete, update, and_

from app.models import Route


def add_route(db: Session, name: str) -> Route:
    route = Route(name=name)
    db.add(route)
    db.commit()
    db.refresh(route)
    
    return route


def get_route(db: Session, route_id: uuid.UUID) -> Route:
    stmt = Select(Route).where(Route.route_id == route_id)
    return db.execute(stmt).scalars().first()


def get_all_route(db: Session):
    stmt = Select(Route)
    return db.execute(stmt).scalars().all()


def update_route(db: Session, route_id: uuid.UUID, name: str):
    stmt = update(Route).where(Route.route_id == route_id).values(name=name)
    db.execute(stmt)
    db.commit()
    
    
def delete_route(db: Session, route_id: uuid.UUID):
    stmt = delete(Route).where(Route.route_id == route_id)
    db.execute(stmt)
    db.commit()