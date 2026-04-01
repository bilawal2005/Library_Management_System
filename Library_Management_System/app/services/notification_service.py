
from typing import List
from beanie import PydanticObjectId
from app.documents.notification import Notification
from app.schemas.notification import NotificationCreate
from app.repositories.notification_repo import (get_notifications_by_member,get_notification_by_id,
                                                create_notification_in_db,mark_notification_as_read_db,
                                                mark_all_notifications_as_read_db,delete_notification_db)
from app.exception import AppException


async def get_member_notifications_helper(member_id: int, skip: int = 0, limit: int = 10) -> List[Notification]:
    notification = await get_notifications_by_member(member_id,skip,limit)
    if not notification:
        raise AppException("No notifications found for this member",status_code=404)
    return notification


async def mark_notification_as_read_helper(notification_id: PydanticObjectId) -> Notification:
    notification = await get_notification_by_id(notification_id)

    if not notification:
        raise AppException("Notification not found",status_code=404)

    return await mark_notification_as_read_db(notification)

async def mark_all_notifications_as_read_helper(member_id: int) -> List[Notification]:
    return await mark_all_notifications_as_read_db(member_id)


async def delete_notification_helper(notification_id: PydanticObjectId):
    notification = await get_notification_by_id(notification_id)

    if not notification:
        raise AppException("Notification not found",status_code=404)

    await delete_notification_db(notification)


async def create_notification(**dataa) -> Notification:
    data=NotificationCreate(**dataa)
    return await create_notification_in_db(data.model_dump())