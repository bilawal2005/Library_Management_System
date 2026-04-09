from typing import List
from uuid import UUID

from beanie import PydanticObjectId

from app.documents.notification import Notification
from app.exception import AppException, handle_exceptions
from app.repositories.notification_repo import (
    create_notification_in_db,
    delete_notification_db,
    get_notification_by_id,
    get_notifications_by_member,
    mark_all_notifications_as_read_db,
    mark_notification_as_read_db,
)
from app.schemas.notification import NotificationCreate


@handle_exceptions("fetching notifications")
async def get_member_notifications_helper(
    member_id: UUID, skip: int = 0, limit: int = 10
) -> List[Notification]:
    return await get_notifications_by_member(member_id, skip, limit)


@handle_exceptions("marking notification as read")
async def mark_notification_as_read_helper(
    notification_id: PydanticObjectId,
) -> Notification:
    notification = await get_notification_by_id(notification_id)

    if not notification:
        raise AppException("Notification not found", status_code=404)

    return await mark_notification_as_read_db(notification)


@handle_exceptions("marking all notifications as read")
async def mark_all_notifications_as_read_helper(
    member_id: UUID,
) -> List[Notification]:
    return await mark_all_notifications_as_read_db(member_id)


@handle_exceptions("deleting notification")
async def delete_notification_helper(notification_id: PydanticObjectId):
    notification = await get_notification_by_id(notification_id)

    if not notification:
        raise AppException("Notification not found", status_code=404)

    await delete_notification_db(notification)


@handle_exceptions("creating notification")
async def create_notification(**kwargs) -> Notification:
    data = NotificationCreate(**kwargs)
    return await create_notification_in_db(data.model_dump())
