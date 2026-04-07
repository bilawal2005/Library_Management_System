from typing import List, Optional

from beanie import PydanticObjectId

from app.documents.notification import Notification


async def get_notifications_by_member(
    member_id: int, skip: int, limit: int
) -> List[Notification]:
    return (
        await Notification.find(Notification.member_id == member_id)
        .skip(skip)
        .limit(limit)
        .to_list()
    )


async def get_notification_by_id(
    notification_id: PydanticObjectId,
) -> Optional[Notification]:
    return await Notification.get(notification_id)


async def create_notification_in_db(data: dict) -> Notification:
    notification = Notification(**data)
    await notification.insert()
    return notification


async def mark_notification_as_read_db(notification: Notification) -> Notification:
    notification.is_read = True
    await notification.save()
    return notification


async def mark_all_notifications_as_read_db(member_id: int) -> List[Notification]:
    notifications = await Notification.find(
        {"member_id": member_id, "is_read": False}
    ).to_list()

    if notifications:
        await Notification.find(
            {"member_id": member_id, "is_read": False}
        ).update({"$set": {"is_read": True}})

    for notification in notifications:
        notification.is_read = True 


    return notifications



async def delete_notification_db(notification: Notification):
    await notification.delete()
