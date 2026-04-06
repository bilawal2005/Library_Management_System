from typing import List

from beanie import PydanticObjectId
from fastapi import APIRouter, Depends, Query

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.services.notification_service import (
    create_notification,
    delete_notification_helper,
    get_member_notifications_helper,
    mark_all_notifications_as_read_helper,
    mark_notification_as_read_helper,
)

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/members/{id}", response_model=List[NotificationResponse])
async def get_member_notifications(
    id: int,
    skip: int = Query(DEFAULT_SKIP, ge=0),
    limit: int = Query(DEFAULT_LIMIT, ge=0, le=MAX_LIMIT),
):
    return await get_member_notifications_helper(id, skip, limit)


@router.put("/{id}/read", response_model=NotificationResponse)
async def mark_notification_as_read(id: PydanticObjectId):
    return await mark_notification_as_read_helper(id)


@router.put("/members/{id}/read_all", response_model=List[NotificationResponse])
async def mark_all_notifications_as_read(id: int):
    return await mark_all_notifications_as_read_helper(id)


@router.delete("/{id}")
async def delete_notification(id: PydanticObjectId):
    await delete_notification_helper(id)
    return {"detail": "Notification deleted successfully"}
