from typing import Annotated
import uuid
from pydantic import BaseModel, ConfigDict, StringConstraints


class RoleBody(BaseModel):
    name: Annotated[str, StringConstraints(to_lower=True)]
    description: str
    
class RoleOut(RoleBody):
    role_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 