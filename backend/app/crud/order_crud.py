import uuid
from pytest import Session
from sqlalchemy import Select, delete, update

from backend.app.models.offices import Order


def add_order(db: Session, user_id: uuid.UUID, status: str, initial_pickup: uuid.UUID, final_drop: uuid.UUID, updated_by: uuid.UUID) -> Order:
    order = Order(user_id=user_id, status=status, initial_pickup=initial_pickup, final_drop=final_drop, updated_by=updated_by)
    db.add(order)
    db.commit()
    db.refresh(order)
    
    return order


def get_order(db: Session, order_id: uuid.UUID) -> Order:
    stmt = Select(Order).where(Order.order_id == order_id)
    return db.execute(stmt).scalars().first()


def update_order(db: Session, order_id: uuid.UUID, user_id: uuid.UUID, status: str, initial_pickup: uuid.UUID, final_drop: uuid.UUID, updated_by: uuid.UUID):
    stmt = update(Order).where(Order.order_id==order_id).values(user_id=user_id, status=status, initial_pickup=initial_pickup, final_drop=final_drop, updated_by=updated_by)
    db.execute(stmt)
    db.commit()
    
    
def delete_order(db: Session, order_id: uuid.UUID):
    stmt = delete(Order).where(Order.order_id == order_id)
    db.execute(stmt)
    db.commit()