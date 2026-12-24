from fastapi import FastAPI
from app.api.v1 import auth_controller, user_controller, employee_controller

app = FastAPI(title="DTS - Auth")

pref = "/api/v1"

# Include your API routes
app.include_router(auth_controller.router, prefix=pref)
app.include_router(user_controller.router, prefix=pref)
app.include_router(employee_controller.router, prefix=pref)
