from fastapi import Depends

from app.schemas.activitylog import (
    ActivityLogRequest,
    BookActivityLogRequest,
    MemberActivityLogRequest,
)
from app.services.activitylog_service import (
    get_activity_logs_service,
    get_book_activity_logs_service,
    get_member_activity_logs_service,
)
from app.utils.response_handler import handle_response


@handle_response()
async def get_activity_logs(
    request: ActivityLogRequest = Depends(),
):
    return await get_activity_logs_service(request)


@handle_response()
async def get_member_activity_logs(
    request: MemberActivityLogRequest = Depends(),
):
    return await get_member_activity_logs_service(request)


@handle_response()
async def get_book_activity_logs(
    request: BookActivityLogRequest = Depends(),
):
    return await get_book_activity_logs_service(request)
