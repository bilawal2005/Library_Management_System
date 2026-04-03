from typing import List, Optional
from beanie import PydanticObjectId

from app.documents.notification import Notification
from app.exception import AppException


async def get_notifications_by_member(
    member_id: int,
    skip: int,
    limit: int
) -> List[Notification]:
    try:
        return await Notification.find(
            Notification.member_id == member_id
        ).skip(skip).limit(limit).to_list()
    except Exception:
        raise AppException("Database error while fetching notifications", 500)


async def get_notification_by_id(
    notification_id: PydanticObjectId
) -> Optional[Notification]:
    try:
        return await Notification.get(notification_id)
    except Exception:
        raise AppException("Database error while fetching notification by id", 500)


async def create_notification_in_db(data: dict) -> Notification:
    try:
        notification = Notification(**data)
        await notification.insert()
        return notification
    except Exception:
        raise AppException("Database error while creating notification", 500)


async def mark_notification_as_read_db(
    notification: Notification
) -> Notification:
    try:
        notification.is_read = True
        await notification.save()
        return notification
    except Exception:
        raise AppException("Database error while updating notification", 500)


async def mark_all_notifications_as_read_db(
    member_id: int
) -> List[Notification]:
    try:
        notifications = await Notification.find(
            Notification.member_id == member_id,
            Notification.is_read == False
        ).to_list()

        if notifications:
            await Notification.find(
                Notification.member_id == member_id,
                Notification.is_read == False
            ).update({"$set": {"is_read": True}})

        return notifications

    except Exception:
        raise AppException("Database error while updating notifications", 500)


async def delete_notification_db(notification: Notification):
    try:
        await notification.delete()
    except Exception:
        raise AppException("Database error while deleting notification", 500)