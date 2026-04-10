import uuid
from pydantic import BaseModel, ConfigDict, EmailStr

    
class UserUpdateBody(BaseModel):
    contact_number: str = "+91 0000000000"
    first_name: str
    last_name: str
    
class BackendUserUpdateIn(UserUpdateBody):
    password: str
    
class UserUpdateOut(UserUpdateBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 