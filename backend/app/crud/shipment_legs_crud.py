import uuid
from requests import Session
from sqlalchemy import Select, delete, update, and_

from app.models import ShipmentLeg


def add_shipment_leg(db: Session, order_id: uuid.UUID, sequence: int, trip_id: uuid.UUID, load_office_id: uuid.UUID, unload_office_id: uuid.UUID, status: str) -> ShipmentLeg:
    shipment_leg = ShipmentLeg(order_id=order_id, sequence=sequence, trip_id=trip_id, load_office_id=load_office_id, unload_office_id=unload_office_id, status=status)
    db.add(shipment_leg)
    db.commit()
    db.refresh(shipment_leg)
    
    return shipment_leg


def get_shipment_leg(db: Session, leg_id: uuid.UUID) -> ShipmentLeg:
    stmt = Select(ShipmentLeg).where(ShipmentLeg.leg_id == leg_id)
    return db.execute(stmt).scalars().first()


def get_all_shipment_leg(db: Session):
    stmt = Select(ShipmentLeg)
    return db.execute(stmt).scalars().all()


def update_shipment_leg(db: Session, leg_id: uuid.UUID, order_id: uuid.UUID, sequence: int, trip_id: uuid.UUID, load_office_id: uuid.UUID, unload_office_id: uuid.UUID, status: str):
    stmt = update(ShipmentLeg).where(ShipmentLeg.leg_id == leg_id).values(order_id=order_id, sequence=sequence, trip_id=trip_id, load_office_id=load_office_id, unload_office_id=unload_office_id, status=status)
    db.execute(stmt)
    db.commit()
    
    
def delete_shipment_leg(db: Session, leg_id: uuid.UUID):
    stmt = delete(ShipmentLeg).where(ShipmentLeg.leg_id == leg_id)
    db.execute(stmt)
    db.commit()