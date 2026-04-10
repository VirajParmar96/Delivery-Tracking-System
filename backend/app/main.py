from fastapi import FastAPI
from app.api.v1 import auth_controller, user_controller, admin_controller, vehicle_controller

app = FastAPI(title="DTS - Backend")

pref = "/api/v1"

# Include your API routes
app.include_router(auth_controller.router, prefix=pref)
app.include_router(user_controller.router, prefix=pref)
app.include_router(admin_controller.router, prefix=pref)
app.include_router(vehicle_controller.router, prefix=pref)
