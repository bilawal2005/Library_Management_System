from functools import wraps
import logging

from fastapi import Request, status
from fastapi.responses import JSONResponse

logger=logging.getLogger(__name__)

class AppException(Exception):
    def __init__(self, message: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = status_code


async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.message})


async def generic_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error occured")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": "Internal server error"},
    )


def handle_exceptions(message: str):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except AppException:
                raise
            except Exception as e:
                raise AppException(f"Something went wrong while {message}", 500)from e

        return wrapper

    return decorator

def handle_exceptions_sync(message:str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            try:
                return func(*args,**kwargs)
            except AppException:
                raise
            except Exception as e:
                raise AppException(f"Something went wrong while {message}", 500)from e
            
        return wrapper
    return decorator