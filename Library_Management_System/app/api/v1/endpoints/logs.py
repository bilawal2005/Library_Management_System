from datetime import datetime
from typing import Optional
from fastapi import Query

from app.services.activitylog_service import (
    get_activity_logs_service,
    get_book_activity_logs_service,
    get_member_activity_logs_service,
)
from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT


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
        action,
        entity_type,
        entity_id,
        member_id,
        start_date,
        end_date,
        skip,
        limit,
    )

    return logs


async def get_member_activity_logs(
    member_id: int,
    skip: int = Query(DEFAULT_SKIP, ge=1, le=MAX_LIMIT),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
):
    return await get_member_activity_logs_service(member_id, skip, limit)


async def get_book_activity_logs(
    book_id: int,
    skip: int = Query(DEFAULT_SKIP, ge=1, le=MAX_LIMIT),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
):
    return await get_book_activity_logs_service(book_id, skip, limit)
