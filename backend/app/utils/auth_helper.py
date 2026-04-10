from functools import wraps
from fastapi import HTTPException
import httpx

def authenticate(allowed_roles: list[str] = None):
    """communicate with auth microservice and get the details of the token user.
       Also authenticate the user roles for the access.
       If the user role is invalid then will raise exception else continue.

    Args:
        func (function): router function

    Raises:
        HTTPException: invalid token or invalid role access
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            token = kwargs.get('access_token')
            if not token:
                raise HTTPException(status_code=401, detail="Token missing")

            async with httpx.AsyncClient() as client:
                # Call your auth microservice
                response = await client.get(
                    "http://127.0.0.1:8001/api/v1/auth/validate/access_token", 
                    params={"access_token": token}
                )
                
                if response.status_code != 200:
                    raise HTTPException(status_code=401, detail="Invalid or expired token")
                
                user_data = response.json()
                user_role = user_data.get("data", {}).get("role")

                # Check if the user's role is in the allowed list
                if allowed_roles and user_role not in allowed_roles:
                    raise HTTPException(
                        status_code=403, 
                        detail=f"Access denied. Required roles: {allowed_roles}"
                    )

                # Pass the data back to the route
                kwargs['user_data'] = user_data
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator



# async def verify_token(access_token: str) -> dict:
#     """communicate with auth microservice and get the details of the token user

#     Args:
#         access_token (str): access token

#     Raises:
#         HTTPException: invalid token

#     Returns:
#         dict: token data
#     """
#     async with httpx.AsyncClient() as client:
#         # Call the external Authentication Service
#         response = await client.get(
#             f"http://127.0.0.1:8001/api/v1/auth/validate/access_token", params={"access_token": access_token}
#         )
        
#         if response.status_code != 200:
#             raise HTTPException(status_code=401, detail="Invalid token")
#         return response.json()
    
    
