import uuid
from pydantic import BaseModel, ConfigDict


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    model_config = ConfigDict(from_attributes=True) 
    
class RefreshToken(BaseModel):
    refresh_token: str
    
class TokenData(BaseModel):
    user_id: uuid.UUID
    client_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True)