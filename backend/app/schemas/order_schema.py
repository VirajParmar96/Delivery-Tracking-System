import uuid
from pydantic import BaseModel


class OrderBody(BaseModel):
    # order_items table
    weight_kg: float
    dimensions: str
    description: str
    
    # order table
    initial_pickup: uuid.UUID
    final_drop: uuid.UUID