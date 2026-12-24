from typing import Annotated
import uuid
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasic
from requests import Session

from app.database.session import get_db
from app.utils.helper import response
from app.services.employee_service import add_employee, update_employee, delete_employee
from app.schemas.employee_schema import EmployeeIn, EmployeeOut, EmployeeUpdateIn


router = APIRouter()
security = HTTPBasic(auto_error=False)


@router.post("/employees/add", tags=["Employee"])
def add_new_employee(db: Annotated[Session, Depends(get_db)], employee: EmployeeIn):
    try:
        new_employee = add_employee(db, employee)
        return response(200, EmployeeOut.model_validate(new_employee), "Employee added successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        # for unexpected server-side errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
    
@router.put("/employees/edit", tags=["Employee"])
async def edit_employee_information(db: Annotated[Session, Depends(get_db)], new_data: EmployeeUpdateIn) -> dict:
    try:
        new_employee = update_employee(db, new_data)
        return response(200, EmployeeOut.model_validate(new_employee), "Employee updated successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    
@router.delete("/employees/delete/{user_id}", tags=["Employee"])
async def remove_employee_information(db: Annotated[Session, Depends(get_db)], user_id: uuid.UUID) -> dict:
    print(user_id)
    try:
        delete_employee(db, user_id)
        return response(200, None, "Employee removed successfully")
    except HTTPException:
        raise # Let other error pass through this
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")