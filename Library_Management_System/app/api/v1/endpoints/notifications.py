from http import HTTPStatus
from uuid import UUID
import logging

from beanie import PydanticObjectId
from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.schemas.response import Response
from app.services.notification_service import (
    delete_notification_helper,
    get_member_notifications_helper,
    mark_all_notifications_as_read_helper,
    mark_notification_as_read_helper,
)

logger = logging.getLogger(__name__)


async def get_member_notifications(
    member_id: UUID,
    pagination: PaginationConfig = Depends(),
):
    try:
        result = await get_member_notifications_helper(
            member_id, pagination.skip, pagination.limit
        )

        logger.info(f"Successfully fetched notifications for member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching notifications: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching notifications: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch notifications",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def mark_notification_as_read(notification_id: PydanticObjectId):
    try:
        result = await mark_notification_as_read_helper(notification_id)

        logger.info(f"Marked notification as read: {notification_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while marking notification read: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while marking notification read: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to update notification",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def mark_all_notifications_as_read(member_id: UUID):
    try:
        result = await mark_all_notifications_as_read_helper(member_id)

        logger.info(f"Marked all notifications as read for member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while marking all notifications read: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while marking all notifications read: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to update notifications",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_notification(notification_id: PydanticObjectId):
    try:
        await delete_notification_helper(notification_id)

        logger.info(f"Deleted notification {notification_id}")

        return Response.build_success_response(
            data={"message": "Notification deleted successfully"},
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while deleting notification: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while deleting notification: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to delete notification",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )