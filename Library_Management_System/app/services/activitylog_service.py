from datetime import datetime
from typing import List, Optional

from app.documents.activity_log import ActivityLog
from app.exception import AppException, handle_exceptions


@handle_exceptions("fetching activity logs")
async def get_activity_logs_service(
    action: Optional[str] = None,
    entity_type: Optional[str] = None,
    entity_id: Optional[int] = None,
    member_id: Optional[int] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    skip: int = 0,
    limit: int = 10,
) -> List[ActivityLog]:

    conditions = []

    if action:
        conditions.append(ActivityLog.action == action)
    if entity_type:
        conditions.append(ActivityLog.entity_type == entity_type)
    if entity_id:
        conditions.append(ActivityLog.entity_id == entity_id)
    if member_id:
        conditions.append(ActivityLog.member_id == member_id)
    if start_date:
        conditions.append(ActivityLog.timestamp >= start_date)
    if end_date:
        conditions.append(ActivityLog.timestamp <= end_date)

    logs = await ActivityLog.find(*conditions).skip(skip).limit(limit).to_list()
    return logs


@handle_exceptions("fetching member activity logs")
async def get_member_activity_logs_service(
    member_id: int,
    skip: int = 0,
    limit: int = 10,
) -> List[ActivityLog]:

    logs = (
        await ActivityLog.find(ActivityLog.member_id == member_id)
        .skip(skip)
        .limit(limit)
        .to_list()
    )
    return logs


@handle_exceptions("fetching book activity logs")
async def get_book_activity_logs_service(
    book_id: int,
    skip: int = 0,
    limit: int = 10,
) -> List[ActivityLog]:

    logs = (
        await ActivityLog.find(
            ActivityLog.entity_type == "BOOK", ActivityLog.entity_id == book_id
        )
        .skip(skip)
        .limit(limit)
        .to_list()
    )

    if not logs:
        raise AppException("No activity logs found for this book", status_code=404)
    return logs
