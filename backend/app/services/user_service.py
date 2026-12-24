import httpx
import uuid
from requests import Session
from app.schemas.user_schema import BackendUserUpdateIn
from app.utils.helpers import use_auth_service
from fastapi import HTTPException

    
AUTH_SERVICE_URL = "http://127.0.0.1:8001/api/v1"

def update_user(user_id: uuid.UUID, new_details: BackendUserUpdateIn):
    payload = {
        "user_id": user_id,
        "first_name": new_details.first_name,
        "last_name": new_details.last_name,
        "password": new_details.password,
        "contact_number": new_details.contact_number
    }
    
    return use_auth_service(payload, endpoint="/users/edit")