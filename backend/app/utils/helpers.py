import time
import requests
from functools import wraps
from app.utils.logger import error_log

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