import uuid
from pydantic import BaseModel, ConfigDict, EmailStr


class UserBody(BaseModel):
    email: EmailStr
    contact_no: str = "+91 0000000000"

class UserIn(UserBody):
    password: str
    
class UserOut(UserBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 