from typing import List

from app.documents.activity_log import ActivityLog
from app.exception import handle_exceptions
from app.schemas.activitylog import (
    ActivityLogRequest,
    BookActivityLogRequest,
    MemberActivityLogRequest,
)


@handle_exceptions("fetching activity logs")
async def get_activity_logs_service(
    request: ActivityLogRequest,
) -> List[ActivityLog]:

    conditions = []

    if request.action:
        conditions.append(ActivityLog.action == request.action)
    if request.entity_type:
        conditions.append(ActivityLog.entity_type == request.entity_type)
    if request.entity_id is not None:
        conditions.append(ActivityLog.entity_id == request.entity_id)
    if request.member_id is not None:
        conditions.append(ActivityLog.member_id == request.member_id)
    if request.start_date:
        conditions.append(ActivityLog.timestamp >= request.start_date)
    if request.end_date:
        conditions.append(ActivityLog.timestamp <= request.end_date)

    return await (
        ActivityLog.find(*conditions)
        .skip(request.pagination.skip)
        .limit(request.pagination.limit)
        .to_list()
    )


@handle_exceptions("fetching member activity logs")
async def get_member_activity_logs_service(
    request: MemberActivityLogRequest,
) -> List[ActivityLog]:

    return await (
        ActivityLog.find(ActivityLog.member_id == request.member_id)
        .skip(request.pagination.skip)
        .limit(request.pagination.limit)
        .to_list()
    )


@handle_exceptions("fetching book activity logs")
async def get_book_activity_logs_service(
    request: BookActivityLogRequest,
) -> List[ActivityLog]:

    return await (
        ActivityLog.find(
            ActivityLog.entity_type == "BOOK",
            ActivityLog.entity_id == request.book_id,
        )
        .skip(request.pagination.skip)
        .limit(request.pagination.limit)
        .to_list()
    )
