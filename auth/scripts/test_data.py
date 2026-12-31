# run this script form auth directory : python -m scripts.test_data

from app.database.session import get_db
from app.crud.client_crud import add_client
from app.crud.role_crud import create_role
from app.crud.user_crud import add_user
from app.crud.user_role_crud import add_user_role
from app.crud.permission_crud import create_permission
from app.crud.role_permission_crud import add_role_permission
from app.utils.auth_helper import get_hashed_password

if __name__ == "__main__":
    # db: Annotated[Session, Depends(get_db)]
    db = next(get_db())
    print("connected to database")
    
    admin_role = create_role(db, "admin", "Admin role with all permissions")
    manager_role = create_role(db, "manager", "Manager role with limited permissions")
    driver_role = create_role(db, "driver", "Driver role with limited permissions")
    customer_role = create_role(db, "customer", "Customer role with limited permissions")
    print("roles created successfully")
    
    write_permission = create_permission(db, "write")
    read_permission = create_permission(db, "read")
    print("permissions created successfully")
    
    add_role_permission(db, admin_role.role_id, write_permission.permissions_id)
    add_role_permission(db, manager_role.role_id, write_permission.permissions_id)
    add_role_permission(db, driver_role.role_id, read_permission.permissions_id)
    add_role_permission(db, customer_role.role_id, read_permission.permissions_id)
    print("role permissions added successfully")

    admin = add_user(db, "admin", "admin", "admin@gmail.com", get_hashed_password("admin@123"), "0000000001")
    manager = add_user(db, "one", "manager", "manager@gmail.com", get_hashed_password("manager@123"), "1000000001")
    driver = add_user(db, "two", "driver", "driver@gmail.com", get_hashed_password("driver@123"), "2000000001")
    customer = add_user(db, "three", "customer", "customer@gmail.com", get_hashed_password("customer@123"), "3000000001")
    print("users created successfully")
    
    add_user_role(db, admin.user_id, admin_role.role_id)
    add_user_role(db, manager.user_id, manager_role.role_id)
    add_user_role(db, driver.user_id, driver_role.role_id)
    add_user_role(db, customer.user_id, customer_role.role_id)
    print("user roles added successfully")
    
    add_client(db, "dts_web_portal", get_hashed_password("client@123"), "[https://app.dts.local/auth/callback](https://app.dts.local/auth/callback)")
    add_client(db, "dts-backend-api", get_hashed_password("client@123"), "null")
    print("client portals added successfully")