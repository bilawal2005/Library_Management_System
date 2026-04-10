from typing import List
from uuid import UUID

from beanie import PydanticObjectId

from app.documents.notification import Notification
from app.exception import AppException
from app.repositories.notification_repo import (
    create_notification_in_db,
    delete_notification_db,
    get_notification_by_id,
    get_notifications_by_member,
    mark_all_notifications_as_read_db,
    mark_notification_as_read_db,
)
from app.schemas.notification import NotificationCreate


async def get_member_notifications_helper(
    member_id: UUID, skip: int = 0, limit: int = 10
) -> List[Notification]:
    try:
        return await get_notifications_by_member(member_id, skip, limit)

    except AppException:
        raise

    except Exception as e:
        raise AppException(
            "Something went wrong while fetching notifications",
            status_code=500,
        ) from e


async def mark_notification_as_read_helper(
    notification_id: PydanticObjectId,
) -> Notification:
    try:
        notification = await get_notification_by_id(notification_id)

        if not notification:
            raise AppException("Notification not found", status_code=404)

        return await mark_notification_as_read_db(notification)

    except AppException:
        raise

    except Exception as e:
        raise AppException(
            "Something went wrong while marking notification as read",
            status_code=500,
        ) from e


async def mark_all_notifications_as_read_helper(
    member_id: UUID,
) -> List[Notification]:
    try:
        return await mark_all_notifications_as_read_db(member_id)

    except AppException:
        raise

    except Exception as e:
        raise AppException(
            "Something went wrong while marking all notifications as read",
            status_code=500,
        ) from e


async def delete_notification_helper(notification_id: PydanticObjectId):
    try:
        notification = await get_notification_by_id(notification_id)

        if not notification:
            raise AppException("Notification not found", status_code=404)

        await delete_notification_db(notification)

    except AppException:
        raise

    except Exception as e:
        raise AppException(
            "Something went wrong while deleting notification",
            status_code=500,
        ) from e


async def create_notification(**kwargs) -> Notification:
    try:
        data = NotificationCreate(**kwargs)
        return await create_notification_in_db(data.model_dump())

    except AppException:
        raise

    except Exception as e:
        raise AppException(
            "Something went wrong while creating notification",
            status_code=500,
        ) from e