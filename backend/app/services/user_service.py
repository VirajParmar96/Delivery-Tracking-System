import httpx
import uuid
from requests import Session
from app.schemas.user_schema import UserUpdateIn
from fastapi import HTTPException

    
AUTH_SERVICE_URL = "http://127.0.0.1:8001/api/v1"

def update_user(user_id: uuid.UUID, new_details: UserUpdateIn):
    payload = {
        "user_id": user_id,
        "first_name": new_details.first_name,
        "last_name": new_details.last_name,
        "password": new_details.password,
        "contact_no": new_details.contact_no
    }

    try:
        with httpx.Client() as client:
            response = client.put(f"{AUTH_SERVICE_URL}/users/edit", json=payload)
            
            # Check if the Auth service returned an error
            if response.status_code != 200:
                raise HTTPException(
                    status_code=response.status_code, 
                    detail=f"Auth service error: {response.text}"
                )
            
            return response.json()
            
    except httpx.RequestError as exc:
        raise HTTPException(status_code=503, detail=f"Auth service unreachable: {exc}")