from fastapi import Depends

from app.services.activitylog_service import (
    get_activity_logs_service,
    get_book_activity_logs_service,
    get_member_activity_logs_service,
)
from app.schemas.activitylog import (
    MemberActivityLogRequest,
    ActivityLogRequest,
    BookActivityLogRequest
)


async def get_activity_logs(
    request: ActivityLogRequest = Depends()
):
    return await get_activity_logs_service(request)


async def get_member_activity_logs(
    request: MemberActivityLogRequest = Depends()
):
    return await get_member_activity_logs_service(request)


async def get_book_activity_logs(
    request: BookActivityLogRequest = Depends()
):
    return await get_book_activity_logs_service(request)