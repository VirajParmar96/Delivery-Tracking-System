import uuid
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from requests import Session
from app.crud.office_crud import get_office
from app.crud.user_office_crud import get_user_office, add_user_office
from app.crud.vehicle import get_vehicle
from app.crud.user_vehicle import get_user_vehicle, add_user_vehicle
from app.schemas.employee_schema import EmployeeUpdateIn
from app.utils.helpers import use_auth_service, employee_roles


def get_employee(user_id: uuid.UUID):
    # payload = {
    #     "user_id": str(user_id)
    # }
    return use_auth_service({}, endpoint=f"/employees/{user_id}", method="GET")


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
    
    return use_auth_service(payload, endpoint="/employees/add", method="POST")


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
    return use_auth_service(json_compatible_payload, endpoint="/employees/edit", method="PUT")


def delete_employee(user_id: uuid.UUID):
    
    return use_auth_service(None, endpoint=f"/employees/delete/{user_id}", method="DELETE")
    
    
def assign_employee_office(db: Session, employee_id: uuid.UUID, office_id: uuid.UUID, user_id: uuid.UUID) -> dict:
    if not get_office(db, office_id):
        raise HTTPException(status_code=404, detail="Invalid office_id")
    employee = get_employee(employee_id)
    role = employee.get("data").get("role")
    if role != "manager":
        raise HTTPException(status_code=400, detail="Employee is not a manager")
    
    if get_user_office(db, employee_id, office_id):
        raise HTTPException(status_code=400, detail="Manager is already assigned to this office")
    
    employee_office = add_user_office(db, employee_id, office_id)
    
    return {
        "user_id": str(employee_office.user_id),
        "office_id": str(employee_office.office_id)
    }
    
    
def assign_vehicle(db: Session, driver_id: uuid.UUID, vehicle_id: uuid.UUID) -> dict:
    vehicle = get_vehicle(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Invalid vehicle_id")
    
    employee = get_employee(driver_id)
    print(employee)
    role = employee.get("data").get("role")
    if role != "driver":
        raise HTTPException(status_code=400, detail="Employee is not a driver")
    
    if get_user_vehicle(db, driver_id, vehicle_id):
        raise HTTPException(status_code=400, detail="Driver is already assigned to this vehicle")
    
    employee_vehicle = add_user_vehicle(db, driver_id, vehicle_id)
    
    return {
        "user_id": str(employee_vehicle.user_id),
        "vehicle_id": str(employee_vehicle.vehicle_id)
    }