from uuid import UUID

from beanie import PydanticObjectId
from fastapi import Depends

from app.constant import PaginationConfig
from app.services.notification_service import (
    delete_notification_helper,
    get_member_notifications_helper,
    mark_all_notifications_as_read_helper,
    mark_notification_as_read_helper,
)
from app.utils.response_handler import handle_response


@handle_response()
async def get_member_notifications(
    member_id: UUID,
    pagination: PaginationConfig = Depends(),
):
    return await get_member_notifications_helper(
        member_id, pagination.skip, pagination.limit
    )


@handle_response()
async def mark_notification_as_read(notification_id: PydanticObjectId):
    return await mark_notification_as_read_helper(notification_id)


@handle_response()
async def mark_all_notifications_as_read(member_id: UUID):
    return await mark_all_notifications_as_read_helper(member_id)


@handle_response()
async def delete_notification(notification_id: PydanticObjectId):
    await delete_notification_helper(notification_id)
    return {"detail": "Notification deleted successfully"}
