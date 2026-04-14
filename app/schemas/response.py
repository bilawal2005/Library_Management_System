"""Response schemas."""

from http import HTTPStatus
from typing import Any

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel


class Response(BaseModel):
    """Response schema."""

    status: str
    errors: str = ""
    data: Any = {}

    @staticmethod
    def build_success_response(data=None, status_code=HTTPStatus.OK):
        """Build success response."""
        response = Response(status="success", errors="", data=data or {})

        return JSONResponse(
            status_code=status_code, content=jsonable_encoder(response)
        )

    @staticmethod
    def build_error_response(
        errors="something went wrong",
        status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        data=None,
    ):
        """Build error response."""
        response = Response(status="error", errors=errors, data=data or {})

        return JSONResponse(
            status_code=status_code, content=jsonable_encoder(response)
        )
