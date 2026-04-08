from functools import wraps
from fastapi import HTTPException
import httpx

def authenticate(func):
    """communicate with auth microservice and get the details of the token user

    Args:
        func (function): router function

    Raises:
        HTTPException: invalid token
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        async with httpx.AsyncClient() as client:
            token = kwargs.get('access_token')
            if not token:
                raise HTTPException(status_code=401, detail="Token missing")
            
            response = await client.get(f"http://127.0.0.1:8001/api/v1/auth/validate/access_token", params={"access_token": token})
            
            if response.status_code != 200:
                raise HTTPException(status_code=401, detail="Invalid token")
            
            kwargs['user_data'] = response.json() 
        return await func(*args, **kwargs)
    return wrapper


async def verify_token(access_token: str) -> dict:
    """communicate with auth microservice and get the details of the token user

    Args:
        access_token (str): access token

    Raises:
        HTTPException: invalid token

    Returns:
        dict: token data
    """
    async with httpx.AsyncClient() as client:
        # Call the external Authentication Service
        response = await client.get(
            f"http://127.0.0.1:8001/api/v1/auth/validate/access_token", params={"access_token": access_token}
        )
        
        if response.status_code != 200:
            raise HTTPException(status_code=401, detail="Invalid token")
        return response.json()
    
    
