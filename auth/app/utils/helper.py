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