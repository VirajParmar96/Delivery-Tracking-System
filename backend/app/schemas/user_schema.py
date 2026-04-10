import uuid
from pydantic import BaseModel, ConfigDict, EmailStr


class UserBody(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    contact_no: str = "+91 0000000000"
    
    
class UserUpdateBody(BaseModel):
    contact_no: str = "+91 0000000000"
    first_name: str
    last_name: str
    
class UserUpdateIn(UserUpdateBody):
    password: str
    
class UserUpdateOut(UserUpdateBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 