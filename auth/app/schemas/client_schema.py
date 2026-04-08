import uuid
from pydantic import BaseModel, ConfigDict


class ClientBody(BaseModel):
    client_name: str
    redirect_url: str

class ClientIn(ClientBody):
    client_secret: str
    
class ClientOut(ClientBody):
    clients_id: uuid.UUID
    model_config = ConfigDict(from_attributes=True) 