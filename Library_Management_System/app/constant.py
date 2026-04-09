
from pydantic import BaseModel,Field

DEFAULT_SKIP = 0
DEFAULT_LIMIT = 10
MAX_LIMIT = 100
SERVICE_BASE_PATH = "/api/v1"

class PaginationConfig(BaseModel):
    skip: int = Field(DEFAULT_SKIP, ge=0,le=MAX_LIMIT, description="Number of items to skip")
    limit: int = Field(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT, description="Maximum number of items to return")
