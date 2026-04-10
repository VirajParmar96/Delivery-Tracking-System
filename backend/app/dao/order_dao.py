import uuid
from requests import Session
from app.models.orders import Order
from sqlalchemy import Select, and_


def get_current_order(db: Session, user_id: uuid.UUID, order_id: uuid.UUID):
    stmt = Select(Order).where(and_(Order.user_id==user_id, Order.order_id==order_id))
    return db.execute(stmt).scalars().first()