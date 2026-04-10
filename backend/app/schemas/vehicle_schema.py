import datetime
import uuid
from pydantic import BaseModel, ConfigDict


class VehicleBody(BaseModel):
    number: str = "AA-00-AA-0000"
    type: str
    status: str
    current_location: uuid.UUID
    latitude: float
    longitude: float
    weight_capacity_kg: float
    
    
class VehicleOut(VehicleBody):
    vehicle_id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    updated_by: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 
    
    
    
class VehicleUpdateIn(VehicleBody):
    vehicle_id: uuid.UUID