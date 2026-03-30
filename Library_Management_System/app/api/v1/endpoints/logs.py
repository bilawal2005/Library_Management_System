
from fastapi import APIRouter,Depends,HTTPException
from typing import List,Optional
from datetime import datetime

from app.dependencies.database import get_db
from app.documents.activity_log import ActivityLog
from app.schemas.activitylog import ActivityLogCreate,ActivityLogResponse

router=APIRouter(prefix="/logs",tags=["Activity Logs"])

@router.get("/",response_model=List[ActivityLogResponse])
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
    query=ActivityLog.find()
    if action:
        query = query.filter(ActivityLog.action == action)
    if entity_type:
        query = query.filter(ActivityLog.entity_type == entity_type)
    if entity_id:
        query = query.filter(ActivityLog.entity_id == entity_id)
    if member_id:
        query = query.filter(ActivityLog.member_id == member_id)
    if start_date:
        query = query.filter(ActivityLog.timestamp >= start_date)
    if end_date:
        query = query.filter(ActivityLog.timestamp <= end_date)

    logs = await query.skip(skip).limit(limit).to_list()
    return logs

@router.get("/member/{member_id}",response_model=List[ActivityLogResponse])
async def get_member_activity_logs(
    member_id: int,
    skip: int = 0,
    limit: int = 10,
):
    logs = await ActivityLog.find(ActivityLog.member_id == member_id).skip(skip).limit(limit).to_list()
    if not logs:
        raise HTTPException(status_code=404, detail="No activity logs found for this member")
    return logs

@router.get("/book/{book_id}",response_model=List[ActivityLogResponse])
async def get_book_activity_logs(
    book_id: int,
    skip: int = 0,
    limit: int = 10,
):
    logs = await ActivityLog.find(ActivityLog.entity_type == "book", ActivityLog.entity_id == book_id).skip(skip).limit(limit).to_list()
    if not logs:
        raise HTTPException(status_code=404,detail="No activity logs found for this book")
    return logs