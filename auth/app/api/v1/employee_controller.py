from typing import Annotated
import uuid
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasic
from requests import Session

from app.database.session import get_db
from app.utils.helper import response
from app.services.employee_service import add_employee, update_employee, delete_employee, get_employee_detail
from app.schemas.employee_schema import EmployeeIn, EmployeeOut, EmployeeUpdateIn


router = APIRouter()
security = HTTPBasic(auto_error=False)


@router.post("/employees/add", tags=["Employee"])
def add_new_employee(db: Annotated[Session, Depends(get_db)], employee: EmployeeIn):
    """Registers a new employee

    Args:
        db (Annotated[Session, Depends): Database instance
        employee (EmployeeIn): Employee details to be added

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: employee details
    """
    try:
        new_employee = add_employee(db, employee)
        return response(200, EmployeeOut.model_validate(new_employee), "Employee added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    

@router.get("/employees/{user_id}", tags=["Employee"]) 
def get_employee_details(db: Annotated[Session, Depends(get_db)], user_id: uuid.UUID):
    """Fetches details of an existing employee

    Args:
        db (Annotated[Session, Depends): Database instance
        user_id (uuid.UUID): UUID of the employee to be fetched

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: employee details
    """
    try:
        employee = get_employee_detail(db, user_id)
        return response(200, employee, "Employee fetched successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")   
    
    
@router.put("/employees/edit", tags=["Employee"])
async def edit_employee_information(db: Annotated[Session, Depends(get_db)], new_data: EmployeeUpdateIn) -> dict:
    """Edit details of the existing employee

    Args:
        db (Annotated[Session, Depends): Database instance
        new_data (EmployeeUpdateIn): New details of the employee to be updated

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: Updated employee details
    """
    try:
        new_employee = update_employee(db, new_data)
        return response(200, EmployeeOut.model_validate(new_employee), "Employee updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.delete("/employees/delete/{user_id}", tags=["Employee"])
async def remove_employee_information(db: Annotated[Session, Depends(get_db)], user_id: uuid.UUID) -> dict:
    """Delete an existing employee details

    Args:
        db (Annotated[Session, Depends): Database instance
        user_id (uuid.UUID): UUID of the employee to be deleted

    Raises:
        HTTPException: unexpected server-side errors

    Returns:
        dict: success status code and message
    """
    print(user_id)
    try:
        delete_employee(db, user_id)
        return response(200, None, "Employee removed successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")