import uuid
from fastapi import APIRouter, HTTPException, Query

from app.schemas.employee_schema import EmployeeIn, EmployeeUpdateIn
from app.services.employee_service import add_employee, update_employee, delete_employee
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response


router = APIRouter()

@router.post("/admin/employees/add", tags=["Admin"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def add_new_employee(employee_details: EmployeeIn,
                   access_token: str,
                   user_data = Query(None, include_in_schema=False),
                   ) -> dict:
    try:
        employee = add_employee(employee_details)
        return employee
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.put("/admin/employees/", tags=["Admin"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def edit_employee_information(new_data: EmployeeUpdateIn,  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        ) -> dict:
    
    try:
        new_employee = update_employee(new_data)
        return new_employee
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.delete("/admin/employees/{emp_id}", tags=["Admin"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def edit_employee_information(  
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        user_id = uuid.UUID
                        ) -> dict:
    
    try:
        return delete_employee(user_id)
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
    
