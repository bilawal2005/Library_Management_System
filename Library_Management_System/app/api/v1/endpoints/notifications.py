
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from beanie import PydanticObjectId

from app.services.notification_service import (get_member_notifications_helper,mark_notification_as_read_helper,
                                               mark_all_notifications_as_read_helper,delete_notification_helper)
from app.schemas.notification import NotificationResponse

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/members/{id}", response_model=List[NotificationResponse])
async def get_member_notifications(id: int, skip: int = 0, limit: int = 10):
    notifications = await get_member_notifications_helper(id,skip,limit)
    if not notifications:
        raise HTTPException(status_code=404, detail="No notifications found for this member")
    
    return notifications


@router.put("/{id}/read", response_model=NotificationResponse)
async def mark_notification_as_read(id: PydanticObjectId):
    notification = await mark_notification_as_read_helper(id)
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    
    return notification

@router.put("/members/{id}/notifications/read_all", response_model=List[NotificationResponse])
async def mark_all_notifications_as_read(id: int):
    notifications = await mark_all_notifications_as_read_helper(id)

    if not notifications:
        raise HTTPException(status_code=404, detail="No unread notifications found for this member")

    return notifications

@router.delete("/{id}")
async def delete_notification(id: PydanticObjectId):
    notification = await delete_notification_helper(id)
    
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")

    
    return {"detail": "Notification deleted successfully"}