from fastapi import APIRouter
from typing import List, Optional
from datetime import datetime

from app.schemas.activitylog import ActivityLogResponse
from app.services.activitylog_service import (
    get_activity_logs_service,
    get_member_activity_logs_service,
    get_book_activity_logs_service,
)

router = APIRouter(prefix="/logs", tags=["Activity Logs"])


@router.get("/", response_model=List[ActivityLogResponse])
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
        action, entity_type, entity_id, member_id,
        start_date, end_date, skip, limit
    )

    return logs


@router.get("/member/{member_id}", response_model=List[ActivityLogResponse])
async def get_member_activity_logs(
    member_id: int,
    skip: int = 0,
    limit: int = 10,
):
    return await get_member_activity_logs_service(member_id, skip, limit)
    


@router.get("/book/{book_id}", response_model=List[ActivityLogResponse])
async def get_book_activity_logs(
    book_id: int,
    skip: int = 0,
    limit: int = 10,
):
    return await get_book_activity_logs_service(book_id, skip, limit)