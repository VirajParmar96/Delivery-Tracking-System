from fastapi import FastAPI
from app.api.v1 import auth_controller

app = FastAPI(title="My FastAPI Project")

pref = "/api/v1"

# Include your API routes
app.include_router(auth_controller.router, prefix=pref)
