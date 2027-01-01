import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from requests import Session
from typing import Annotated

from app.database.session import get_db
from app.schemas.employee_schema import EmployeeIn, EmployeeUpdateIn
from app.services.employee_service import add_employee, update_employee, delete_employee, assign_employee_office
from app.utils.auth_helper import authenticate
from app.utils.logger import log_args_and_response
from app.utils.helpers import response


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
        return response(200, employee, "Employee added successfully")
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
        return response(200, new_employee, "Employee information updated successfully")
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
        employee = delete_employee(user_id)
        return response(200, employee, "Employee deleted successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
@router.post("/admin/employees/assign-office", tags=["Admin"])
@authenticate(allowed_roles=["admin"])
@log_args_and_response
async def assign_manager_to_office(db: Annotated[Session, Depends(get_db)], 
                        access_token: str,
                        user_data = Query(None, include_in_schema=False),
                        manager_id = uuid.UUID,
                        office_id = uuid.UUID
                        ) -> dict:
    
    try:
        office = assign_employee_office(db, manager_id, office_id, user_data["data"]["user_id"])
        return response(200, office, "Manager assigned to office successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
    
