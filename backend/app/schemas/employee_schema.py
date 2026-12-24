import uuid
from pydantic import BaseModel, EmailStr


class EmployeeBody(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    contact_number: str = "+91 0000000000"
    
class EmployeeIn(EmployeeBody):
    role: str
    password: str
    

class EmployeeUpdateBody(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    contact_number: str = "+91 0000000000"
    
    
class EmployeeUpdateIn(EmployeeBody):
    user_id: uuid.UUID
    role: str
    password: str

