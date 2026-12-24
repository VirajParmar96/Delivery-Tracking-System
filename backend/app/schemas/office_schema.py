import datetime
import uuid
from pydantic import BaseModel, ConfigDict


class OfficeBody(BaseModel):
    latitude: float
    longitude: float
    address: str
    city: str
    state: str
    postal_code: int
    
    
class OfficeOut(OfficeBody):
    office_id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    updated_by: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 
    
    
    
class OfficeUpdateIn(OfficeBody):
    office_id: uuid.UUID