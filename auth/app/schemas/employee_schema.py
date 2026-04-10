import uuid
from pydantic import BaseModel, ConfigDict, EmailStr


class EmployeeBody(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    contact_number: str

class EmployeeIn(EmployeeBody):
    role: str
    password: str
    
class EmployeeOut(EmployeeBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 
    
class EmployeeUpdateBody(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    contact_number: str
    
class EmployeeUpdateIn(EmployeeUpdateBody):
    user_id: str
    role: str
    password: str
    
class EmployeeUpdateOut(EmployeeBody):
    user_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 