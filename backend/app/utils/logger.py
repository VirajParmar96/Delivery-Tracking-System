from functools import wraps
import logging

def log_args_and_response(func):
    """ This function will write logs before the function is called.
        Execute the function and store the result
        Again write the log of the function after execution with result
        Logs are stored in another file
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        
        # stores logs in access.log file
        logging.basicConfig(filename="app\\logs\\access.log",
                            format='%(asctime)s %(levelname)s: %(message)s',
                            filemode='w')
        
        logger = logging.getLogger()
        logger.setLevel(logging.DEBUG)
        
        logger.info(f"Calling function '{func.__name__}' with args: {args} and kwargs: {kwargs}")
        result = func(*args, **kwargs)
        logger.info(f"Function '{func.__name__}' returned: {result}")
        return result
    return wrapper


def error_log(func_name, total_attempt, err) -> None :
    """Logs the error into different file

    Args:
        func_name (string): contains the name of the function passed
        total_attempt (int): total numbers of the attempts after exception
        err (str): the description of the error
    """
    # stores logs in access.log file
    logging.basicConfig(filename="app/logs/access.log",
                        format='%(asctime)s %(levelname)s: %(message)s',
                        filemode='w')
    
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    logger.error(f"Call to '{func_name}' failed after {total_attempt+1} attempts, error message: {err}")