from typing import Annotated
import uuid
from pydantic import BaseModel, ConfigDict, StringConstraints


class PermissionBody(BaseModel):
    name: Annotated[str, StringConstraints(to_lower=True)]
    
class PermissionOut(PermissionBody):
    permissions_id: int
    model_config = ConfigDict(from_attributes=True) 