import uuid
from requests import Session
from sqlalchemy import Select
from app.models.shipment_legs import ShipmentLeg

def get_shipment_legs(db: Session, order_id: uuid.UUID):
    stmt = Select(ShipmentLeg).where(ShipmentLeg.order_id==order_id).order_by(ShipmentLeg.sequence)
    return db.execute(stmt).scalars().all()