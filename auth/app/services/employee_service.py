import uuid
from fastapi import HTTPException
from app.schemas.employee_schema import EmployeeIn
from requests import Session

from app.crud.role_crud import get_role, get_role_by_id
from app.crud.user_crud import add_user, delete_user, get_user, get_user_by_id, update_complete_user
from app.crud.user_role_crud import add_user_role, delete_user_role, get_user_and_role, update_user_role
from app.models.users import User
from app.utils.auth_helper import get_hashed_password
from app.dao.user_dao import get_user_role


def add_employee(db: Session, emp_data: EmployeeIn) -> User:
    """creates new employee and adds it to the database

    Args:
        db (Session): database instance
        email (str): email of the employee
        first_name (str): first name of the employee
        last_name (str): last name of the employee
        contact_no (str): phone number of the employee
        password (str): plain password of the employee

    Raises:
        HTTPException: if the employee already exist

    Returns:
        User: details of the employee
    """
    if get_user(db, emp_data.email):
        raise HTTPException(status_code=409, detail="User with same email already exist")
    
    existing_role = get_role(db, emp_data.role)
    if not existing_role:
        raise HTTPException(status_code=404, detail="Given role doesn't exist")
    
    hash_password = get_hashed_password(emp_data.password)
    employee = add_user(db, emp_data.first_name, emp_data.last_name, emp_data.email, hash_password, emp_data.contact_number)
    
    # update the role of the user
    add_user_role(db, employee.user_id, existing_role.role_id)
    
    return employee

def get_employee_detail(db: Session, employee_id: uuid.UUID) -> dict:
    """fetches the details of an existing employee

    Args:
        db (Session): database instance
        employee_id (uuid.UUID): unique id of the employee

    Raises:
        HTTPException: if the employee doesn't exist

    Returns:
        dict: details of the employee
    """
    employee = get_user_by_id(db, employee_id)
    
    if not employee:
        raise HTTPException(status_code=404, detail="User with this id doesn't exist")
    user_role = get_user_and_role(db, employee.user_id)
    role = get_role_by_id(db, user_role.role_id).name
    
    if role not in ["manager", "admin", "driver"]:
        raise HTTPException(status_code=404, detail="User with this id is not an employee")
    
    return {
        "user_id": employee.user_id,
        "first_name": employee.first_name,
        "last_name": employee.last_name,
        "email": employee.email,
        "contact_number": employee.contact_number,
        "role": role
    }


def update_employee(db: Session, emp: EmployeeIn) -> User:
    """update the existing employee information including role

    Args:
        db (Session): database instance
        emp (EmployeeIn): pydantic model of employee including the employee's new details

    Raises:
        HTTPException: if employee doesn't exist
        HTTPException: if role given doesn't exist

    Returns:
        User: new details of employee
    """
    user = get_user_by_id(db, emp.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User with this id doesn't exist")
    
    # get the new role details
    default_role = get_role(db, emp.role)
    if not default_role:
        raise HTTPException(status_code=404, detail="Given role doesn't exist")
    
    #get user_role instance
    uer_role = get_user_and_role(db, emp.user_id)
    
    # get the current role name of the user
    current_role = get_user_role(user)
    
    if not current_role:
        # update the role of the user
        add_user_role(db, uer_role, default_role.role_id)
    elif current_role != default_role:
        update_user_role(db, uer_role, default_role.role_id)
    
    hash_password = get_hashed_password(emp.password)
    user = update_complete_user(db, emp.user_id, emp.first_name, emp.last_name, hash_password, emp.contact_number, emp.email)
    
    return user


def delete_employee(db: Session, user_id: uuid.UUID):
    """delete user data and role form the database

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of the user

    Raises:
        HTTPException: if the user_id is invalid
    """
    user = get_user_by_id(db, user_id)
    if not user: 
        raise HTTPException(status_code=404, detail="User with this id doesn't exist")
    
    #get user_role instance
    user_role = get_user_and_role(db, user_id)
    
    if user_role:
        delete_user_role(db, user_id)
        
    delete_user(db, user_id)