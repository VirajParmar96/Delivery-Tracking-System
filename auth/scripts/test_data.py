from typing import Annotated
from requests import Session
from fastapi import Depends

from app.database.session import get_db
from auth.app.crud.client_crud import add_client
from auth.app.crud.role_crud import create_role
from auth.app.crud.user_crud import add_user
from auth.app.crud.user_role_crud import add_user_role
from auth.app.crud.permission_crud import create_permission
from auth.app.crud.role_permission_crud import add_role_permission

if __name__ == "__main__":
    db: Annotated[Session, Depends(get_db)]
    print("connected to database")
    
    admin_role = create_role(db, "admin", "Admin role with all permissions")
    manager_role = create_role(db, "manager", "Manager role with limited permissions")
    driver_role = create_role(db, "driver", "Driver role with limited permissions")
    customer_role = create_role(db, "customer", "Customer role with limited permissions")
    print("roles created successfully")
    
    write_permission = create_permission(db, "write")
    read_permission = create_permission(db, "read")
    print("permissions created successfully")
    
    add_role_permission(db, admin_role.role_id, write_permission.permission_id)
    add_role_permission(db, manager_role.role_id, write_permission.permission_id)
    add_role_permission(db, driver_role.role_id, read_permission.permission_id)
    add_role_permission(db, customer_role.role_id, read_permission.permission_id)
    print("role permissions added successfully")

    admin = add_user(db, "admin", "admin", "admin@gmail.com", "admin@123", "0000000001")
    manager = add_user(db, "one", "manager", "manager@gmail.com", "manager@123", "1000000001")
    driver = add_user(db, "two", "driver", "driver@gmail.com", "driver@123", "2000000001")
    customer = add_user(db, "three", "customer", "customer@gmail.com", "customer@123", "3000000001")
    print("users created successfully")
    
    add_user_role(db, admin.user_id, admin_role.role_id)
    add_user_role(db, manager.user_id, manager_role.role_id)
    add_user_role(db, driver.user_id, driver_role.role_id)
    add_user_role(db, customer.user_id, customer_role.role_id)
    print("user roles added successfully")
    
    add_client(db, "admin_portal", "client@123", "http://localhost:8000/admin/callback")
    add_client(db, "manager_portal", "client@123", "http://localhost:8000/manager/callback")
    add_client(db, "driver_portal", "client@123", "http://localhost:8000/driver/callback")
    add_client(db, "customer_portal", "client@123", "http://localhost:8000/customer/callback")
    print("client portals added successfully")