from typing import List
import uuid
from pydantic import BaseModel, ConfigDict

class RouteOffice(BaseModel):
    office_id: uuid.UUID
    sequence: int
    distance_km: float
    
    model_config = ConfigDict(from_attributes=True)

class RouteBody(BaseModel):
    name: str
    via: List[RouteOffice]
    
    model_config = ConfigDict(from_attributes=True)
    
class RouteOfficeUpdate(BaseModel):
    route_id: uuid.UUID
    office_id: uuid.UUID
    sequence: int
    distance_km: float
    
    model_config = ConfigDict(from_attributes=True)
    
class RouteUpdateIn(BaseModel):
    route_id: uuid.UUID
    name: str
    via: List[RouteOfficeUpdate]
    
    model_config = ConfigDict(from_attributes=True)
    
    