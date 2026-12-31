from typing import Annotated
import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from requests import Session
from app.utils.auth_helper import authenticate
from app.utils.helpers import response
from app.utils.logger import log_args_and_response
from app.database.session import get_db
from app.schemas.order_schema import OrderBody
from app.services.order_service import place_order, get_order_history, track_order
from app.services.user_service import update_user
from app.schemas.user_schema import BackendUserUpdateIn


router = APIRouter()

@router.post("/customer/send-delivery", tags=["Customer"])
@authenticate(allowed_roles=["customer", "admin", "manager"])
@log_args_and_response
async def place_a_delivery(db: Annotated[Session, Depends(get_db)],
                   order_details: OrderBody,
                   
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        order = place_order(db, user_data["data"]["user_id"], order_details)
        return response(200, order, "Your order is placed successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/customer/track-order/{order_id}", tags=["Customer"])
@authenticate(allowed_roles=["customer", "admin", "manager"])
@log_args_and_response
async def track_your_order(db: Annotated[Session, Depends(get_db)],
                           order_id: uuid.UUID,
                           access_token: str,
                           user_data = Query(None, include_in_schema=False),
                           ) -> dict:
    try:
        history = track_order(db, user_data["data"]["user_id"], order_id)
        return response(200, history, "Order track fetched successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.get("/customer/history", tags=["Customer"])
@authenticate(allowed_roles=["customer", "admin", "manager"])
@log_args_and_response
async def show_history(db: Annotated[Session, Depends(get_db)],
                       access_token: str,
                       user_data = Query(None, include_in_schema=False),
                       ) -> dict:
    try:
        history = get_order_history(db, user_data["data"]["user_id"])
        return response(200, history, "Order history fetched successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.put("/customer/edit", tags=["Customer"])
@authenticate(allowed_roles=["customer"])
@log_args_and_response
async def edit_your_information(new_data: BackendUserUpdateIn,  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        ) -> dict:
    
    try:
        new_user = update_user(user_data["data"]["user_id"], new_data)
        return new_user
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")