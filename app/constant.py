"""Application constants and configuration."""

from fastapi import Query

DEFAULT_SKIP = 0
DEFAULT_LIMIT = 10
MAX_LIMIT = 100
SERVICE_BASE_PATH = "/api/v1"


class PaginationConfig:
    """Configuration for pagination parameters."""

    def __init__(
        self,
        skip: int = Query(
            DEFAULT_SKIP,
            ge=0,
            le=MAX_LIMIT,
            description="Number of items to skip",
        ),
        limit: int = Query(
            DEFAULT_LIMIT,
            ge=0,
            le=MAX_LIMIT,
            description="Maximum number of items to return",
        ),
    ):
        self.skip = skip
        self.limit = limit
