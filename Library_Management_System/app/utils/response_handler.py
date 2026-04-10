from functools import wraps
from http import HTTPStatus

from app.exception import AppException
from app.schemas.response import Response
from app.utils.logger import logger


def handle_response(success_status=HTTPStatus.OK):
    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            try:
                result = await func(*args, **kwargs)

                return Response.build_success_response(
                    data=result,
                    status_code=success_status,
                )

            except AppException as e:
                logger.error(f"Service error: {e}", exc_info=True)

                return Response.build_error_response(
                    errors=e.message,
                    status_code=e.status_code,
                )

            except Exception:
                logger.error("Unexpected error", exc_info=True)

                return Response.build_error_response(
                    errors="Internal server error",
                    status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                )

        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)

                return Response.build_success_response(
                    data=result,
                    status_code=success_status,
                )

            except AppException as e:
                logger.error(f"Service error: {e}", exc_info=True)

                return Response.build_error_response(
                    errors=e.message,
                    status_code=e.status_code,
                )

            except Exception:
                logger.error("Unexpected error", exc_info=True)

                return Response.build_error_response(
                    errors="Internal server error",
                    status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                )

        # Detect async or sync function
        if callable(func):
            import inspect

            if inspect.iscoroutinefunction(func):
                return async_wrapper
            return sync_wrapper

    return decorator
