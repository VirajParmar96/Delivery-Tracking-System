import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from requests import Session
from typing import Annotated

from app.database.session import get_db
from app.schemas.employee_schema import EmployeeIn, EmployeeUpdateIn
from app.services.employee_service import assign_vehicle
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response
from app.utils.helpers import response


router = APIRouter()

# @router.post("/manager/employees/add", tags=["Manager"])
# @authenticate(allowed_roles=["admin", "manager"])
# @log_args_and_response
# async def add_new_employee(employee_details: EmployeeIn,
#                    access_token: str,
#                    user_data = Query(None, include_in_schema=False),
#                    ) -> dict:
#     try:
#         employee = add_employee_as_manager(employee_details)
#         return employee
#     except HTTPException:
#         raise # Let other error pass through this
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
# @router.put("/manager/employees/", tags=["Manager"])
# @authenticate(allowed_roles=["admin","manager"])
# @log_args_and_response
# async def edit_employee_information(new_data: EmployeeUpdateIn,  
#                         access_token: str,
#                         user_data = Query(None, include_in_schema=False),
#                         ) -> dict:
    
#     try:
#         new_employee = update_employee_as_manager(new_data)
#         return new_employee
#     except HTTPException:
#         raise # Let other error pass through this
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
# @router.delete("/manager/employees/{emp_id}", tags=["Manager"])
# @authenticate(allowed_roles=["admin", "manager"])
# @log_args_and_response
# async def edit_employee_information(  
#                         access_token: str,
#                         user_data = Query(None, include_in_schema=False),
#                         user_id = uuid.UUID
#                         ) -> dict:
    
#     try:
#         return delete_employee_as_manager(user_id)
#     except HTTPException:
#         raise # Let other error pass through this
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.post("/manager/assign-vehicle", tags=["Manager"])
@authenticate(allowed_roles=["admin", "manager"])
@log_args_and_response
async def assign_vehicle_to_driver(db: Annotated[Session, Depends(get_db)],
                                    driver_id: uuid.UUID,
                                    vehicle_id: uuid.UUID,
                                    access_token: str,
                                    user_data = Query(None, include_in_schema=False),
                                    ) -> dict:
    
    try:
        vehicle = assign_vehicle(db, driver_id, vehicle_id)
        return response(200, vehicle, "Vehicle assigned to driver successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
    
