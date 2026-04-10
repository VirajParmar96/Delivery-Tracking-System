import uuid
from pydantic import BaseModel, ConfigDict, EmailStr


class UserBody(BaseModel):
    email: EmailStr
    contact_no: str = "+91 0000000000"
    first_name: str
    last_name: str

class UserIn(UserBody):
    password: str
    
class UserOut(UserBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 
    
class UserUpdateBody(BaseModel):
    user_id: uuid.UUID
    contact_no: str = "+91 0000000000"
    first_name: str
    last_name: str
    
class UserUpdateIn(UserUpdateBody):
    password: str
    
class UserUpdateOut(UserUpdateBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 