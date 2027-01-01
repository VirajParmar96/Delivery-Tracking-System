from fastapi import FastAPI
from app.api.v1 import auth_controller, user_controller, admin_controller, manager_controller, vehicle_controller, office_controller, routes_controller, driver_controller

app = FastAPI(title="DTS - Backend")

pref = "/api/v1"

# Include your API routes
app.include_router(auth_controller.router, prefix=pref)
app.include_router(user_controller.router, prefix=pref)
app.include_router(admin_controller.router, prefix=pref)
app.include_router(vehicle_controller.router, prefix=pref)
app.include_router(office_controller.router, prefix=pref)
app.include_router(routes_controller.router, prefix=pref)
app.include_router(manager_controller.router, prefix=pref)
app.include_router(driver_controller.router, prefix=pref)
