import uuid
from requests import Session
from sqlalchemy import Select, delete, update

from app.models import OrderItem


def add_order_item(db: Session, order_id: uuid.UUID, weight_kg: float,  dimensions: str, description: str) -> OrderItem:
    order_item = OrderItem(order_id=order_id, weight_kg=weight_kg, dimensions=dimensions, description=description)
    db.add(order_item)
    db.commit()
    db.refresh(order_item)
    
    return order_item


def get_order_item(db: Session, item_id: uuid.UUID) -> OrderItem:
    stmt = Select(OrderItem).where(OrderItem.item_id == item_id)
    return db.execute(stmt).scalars().first()


def get_all_order_item(db: Session):
    stmt = Select(OrderItem)
    return db.execute(stmt).scalars().all()


def update_order_item(db: Session, item_id: uuid.UUID, order_id: uuid.UUID, weight_kg: float,  dimensions: str, description: str):
    stmt = update(OrderItem).where(OrderItem.item_id==item_id).values(order_id=order_id, weight_kg=weight_kg, dimensions=dimensions, description=description)
    db.execute(stmt)
    db.commit()
    
    
def delete_order_item(db: Session, item_id: uuid.UUID):
    stmt = delete(OrderItem).where(OrderItem.item_id == item_id)
    db.execute(stmt)
    db.commit()