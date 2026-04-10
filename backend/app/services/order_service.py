import uuid
from fastapi import HTTPException
from requests import Session
from app.schemas.order_schema import OrderBody
from app.crud.office_crud import get_office
from app.crud.order_crud import add_order, get_all_user_orders
from app.dao.order_dao import get_current_order
from app.dao.shipment_legs_dao import get_shipment_legs
from app.crud.order_items_crud import add_order_item
from app.utils.permissions import can_place_order, tracking_permissions


def place_order(db: Session, user_id: uuid.UUID, user_role: str, order_data: OrderBody) -> dict:
    if user_role not in can_place_order:
        raise HTTPException(status_code=401, detail="Invalid person to place the order")
    
    if order_data.initial_pickup == order_data.final_drop:
        raise HTTPException(status_code=400, detail="Initial pickup and final drop cannot be same")
    
    if not get_office(db, order_data.initial_pickup):
        raise HTTPException(status_code=400, detail="Invalid initial pickup office id")
    
    if not get_office(db, order_data.final_drop):
        raise HTTPException(status_code=400, detail="Invalid final drop office id")
    
    
    order = add_order(db, user_id, order_data.initial_pickup, order_data.final_drop)
    order_item = add_order_item(db, order.order_id, order_data.weight_kg, order_data.dimensions, order_data.description)
    
    return{
        "order_id": order.order_id,
        "initial_pickup": order.initial_pickup, 
        "final_drop": order.final_drop,
        "description": order_item.description,
        "weight_kg": order_item.weight_kg,
        "dimensions": order_item.dimensions
    }
    
    
def get_order_history(db: Session, user_id: uuid.UUID, user_role: str) -> list:
    if user_role not in can_place_order:
        raise HTTPException(status_code=401, detail="Invalid role to access")
    
    orders = get_all_user_orders(db, user_id)
    
    history = []
    for order in orders:
        history.append({
            "order_id": order.order_id,
            "status": order.status,
            "initial_pickup": order.initial_pickup,
            "final_drop": order.final_drop,
            "created_at": order.created_at,
            "updated_at": order.updated_at
        })
        
    return history


def track_order(db: Session, user_id: uuid.UUID, user_role: str, order_id: uuid.UUID) -> list:
    if user_role not in tracking_permissions:
        raise HTTPException(status_code=401, detail="Invalid role to access")
    
    current_order = get_current_order(db, user_id, order_id)
    
    if not current_order:
        raise HTTPException(status_code=401, detail="Order doesn't belong to this user")
    
    shipment_legs = get_shipment_legs(db, order_id)
    
    track = []
    for leg in shipment_legs:
        track.append({
            "leg_id": leg.leg_id,
            "sequence": leg.sequence,
            "trip_id": leg.trip_id,
            "load_office_id": leg.load_office_id,
            "unload_office_id": leg.unload_office_id,
            "status": leg.status
        })
        
    return track