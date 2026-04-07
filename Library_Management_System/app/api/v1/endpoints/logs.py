from datetime import datetime
from typing import  Optional

from app.services.activitylog_service import (
    get_activity_logs_service,
    get_book_activity_logs_service,
    get_member_activity_logs_service,
)


async def get_activity_logs(
    action: Optional[str] = None,
    entity_type: Optional[str] = None,
    entity_id: Optional[int] = None,
    member_id: Optional[int] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    skip: int = 0,
    limit: int = 10,
):
    logs = await get_activity_logs_service(
        action, entity_type, entity_id, member_id, start_date, end_date, skip, limit
    )

    return logs


async def get_member_activity_logs(
    member_id: int,
    skip: int = 0,
    limit: int = 10,
):
    return await get_member_activity_logs_service(member_id, skip, limit)


async def get_book_activity_logs(
    book_id: int,
    skip: int = 0,
    limit: int = 10,
):
    return await get_book_activity_logs_service(book_id, skip, limit)
