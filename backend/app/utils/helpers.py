import time
from fastapi import HTTPException
import requests
import httpx
from functools import wraps
from app.utils.logger import error_log

employee_roles = ["admin", "manager", "driver"]


def retry(func,retries=3):
    """if any exception occurs then, it will retry 3 times with some delay

    Args:
        func (function): the input function
        retries (int, 3): Defaults to 3.

    Raises:
        re: exception desctiption

    Returns:
        function: wrapper
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        attempt_no = 0
        
        while attempt_no < retries:
            try:
                return func(*args, **kwargs)
            except requests.exceptions.RequestException as re:
                error_log(func.__name__, attempt_no, re)
                if attempt_no == retries-1:
                    raise re
                time.sleep(3)
                attempt_no += 1
    return wrapper

def response(status: int, data: any, message: str) -> dict:
    """Pre defined response format for router

    Args:
        status (int): status code of response
        data (any): data of the response
        message (str): message of the response

    Returns:
        dict: status, data, message in custom response format
    """
    return {
        "status": status,
        "data": data,
        "message": message
    }
    
    

AUTH_SERVICE_URL = "http://127.0.0.1:8001/api/v1"

def use_auth_service(payload: dict, endpoint: str, method: str) -> dict:

    try:
        with httpx.Client() as client:
            response = client.request(
                method=method,
                url = f"{AUTH_SERVICE_URL}{endpoint}", 
                json=payload)
            
            # Check if the Auth service returned an error
            if response.status_code != 200:
                raise HTTPException(
                    status_code=response.status_code, 
                    detail=f"Auth service error: {response.text}"
                )
            
            return response.json()
            
    except httpx.RequestError as exc:
        raise HTTPException(status_code=503, detail=f"Auth service unreachable: {exc}")
