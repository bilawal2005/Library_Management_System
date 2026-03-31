
from typing import List
from beanie import PydanticObjectId
from app.documents.notification import Notification
from app.schemas.notification import NotificationCreate


async def get_member_notifications_helper(member_id: int, skip: int = 0, limit: int = 10) -> List[Notification]:
    notifications = await Notification.find(
        Notification.member_id == member_id
    ).skip(skip).limit(limit).to_list()

    return notifications


async def mark_notification_as_read_helper(notification_id: PydanticObjectId) -> Notification:
    notification = await Notification.get(notification_id)

    if not notification:
        return None

    notification.is_read = True
    await notification.save()

    return notification

async def mark_all_notifications_as_read_helper(member_id: int) -> List[Notification]:
    notifications = await Notification.find(
        Notification.member_id == member_id,
        Notification.is_read == False
    ).to_list()

    for notification in notifications:
        notification.is_read = True
        await notification.save()

    return notifications


async def delete_notification_helper(notification_id: PydanticObjectId)-> dict:
    notification = await Notification.get(notification_id)

    if not notification:
        return None

    await notification.delete()
    return True


async def create_notification(**dataa) -> Notification:
    data=NotificationCreate(**dataa)
    notification = Notification(**data.model_dump())
    await notification.insert()
    return notification