
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from datetime import datetime
from sqlalchemy.orm import Session
from beanie import PydanticObjectId

from app.dependencies.database import get_db
from app.documents.notification import Notification
from app.schemas.notification import NotificationResponse

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.get("/members/{id}", response_model=List[NotificationResponse])
async def get_member_notifications(id: int, skip: int = 0, limit: int = 10):
    notifications = await Notification.find(Notification.member_id == id).skip(skip).limit(limit).to_list()    
    if not notifications:
        raise HTTPException(status_code=404, detail="No notifications found for this member")
    
    return notifications


@router.put("/{id}/read", response_model=NotificationResponse)
async def mark_notification_as_read(id: PydanticObjectId):
    notification = await Notification.get(id)    
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    
    notification.is_read = True
    await notification.save()
    
    return notification

@router.put("/members/{id}/notifications/read_all", response_model=List[NotificationResponse])
async def mark_all_notifications_as_read(id: int):
    notifications = await Notification.find(Notification.member_id == id, Notification.is_read == False).to_list()

    if not notifications:
        raise HTTPException(status_code=404, detail="No unread notifications found for this member")
    
    for notification in notifications:
        notification.is_read = True
        await notification.save()

    return notifications

@router.delete("/{id}")
async def delete_notification(id: PydanticObjectId):
    notification = await Notification.get(id)
    
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    
    await notification.delete()
    
    return {"detail": "Notification deleted successfully"}