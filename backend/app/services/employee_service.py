import uuid
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from requests import Session
from app.schemas.employee_schema import EmployeeUpdateIn
from app.utils.helpers import use_auth_service, employee_roles


def add_employee(emp_details: EmployeeUpdateIn):
    if emp_details.role not in employee_roles:
        raise HTTPException(status_code=400, detail="Invalid role of employee")
    
    payload = {
        "first_name": emp_details.first_name,
        "last_name": emp_details.last_name,
        "email": emp_details.email,
        "password": emp_details.password,
        "contact_number": emp_details.contact_number,
        "role": emp_details.role
    }
    
    return use_auth_service(payload, endpoint="/employees/add")


def update_employee(new_details: EmployeeUpdateIn):
    # if new_details.role not in employee_roles:
    #     raise HTTPException(status_code=400, detail="Invalid role of employee")
    
    payload = {
        "user_id": new_details.user_id,
        "first_name": new_details.first_name,
        "last_name": new_details.last_name,
        "email": new_details.email,
        "password": new_details.password,
        "contact_number": new_details.contact_number,
        "role": new_details.role
    }
    # UUID cannot be serializable
    json_compatible_payload = jsonable_encoder(payload)
    return use_auth_service(json_compatible_payload, endpoint="/employees/edit")


def delete_employee(user_id: uuid.UUID):
    
    return use_auth_service(None, endpoint=f"/employees/delete/{user_id}", method="DELETE")