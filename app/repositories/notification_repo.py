"""Notification repository module."""

from typing import List, Optional
from uuid import UUID

from beanie import PydanticObjectId

from app.documents.notification import Notification
from app.exception import AppException
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.utils.tracing import traced_class


@traced_class
class NotificationRepository:
    """Repository for managing notification database operations."""

    async def get_notifications_by_member(
        self, member_id: UUID, skip: int, limit: int
    ) -> List[Notification]:
        """Retrieve a paginated list of notifications for a specific member."""
        return (
            await Notification.find(Notification.member_id == member_id)
            .skip(skip)
            .limit(limit)
            .to_list()
        )

    async def get_notification_by_id(
        self,
        notification_id: PydanticObjectId,
    ) -> Optional[Notification]:
        """Retrieve a notification by ID."""
        return await Notification.get(notification_id)

    async def create_notification_service(self, data: dict) -> Notification:
        """Create a new notification in the database."""
        notification = Notification(**data)
        await notification.insert()
        return notification

    async def mark_notification_as_read_db(
        self,
        notification: Notification,
    ) -> Notification:
        """Mark a notification as read in the database."""
        notification.is_read = True
        await notification.save()
        return notification

    async def mark_all_notifications_as_read_db(
        self,
        member_id: UUID,
    ) -> List[Notification]:
        """Mark all unread notifications for a member as read."""
        await Notification.find(
            {"member_id": member_id, "is_read": False}
        ).update({"$set": {"is_read": True}})

        return await Notification.find({"member_id": member_id}).to_list()

    async def delete_notification_db(self, notification: Notification):
        """Delete a notification from the database."""
        await notification.delete()

    async def get_member_notifications(
        self, member_id: UUID, skip: int, limit: int
    ) -> List[NotificationResponse]:
        """Retrieve paginated notifications for a member with validation."""
        try:
            notifications = await self.get_notifications_by_member(
                member_id, skip, limit
            )
            return [
                NotificationResponse.model_validate(notification)
                for notification in notifications
            ]
        except Exception:
            raise AppException(
                "Something went wrong while fetching notifications",
                status_code=500,
            )

    async def mark_notification_as_read(
        self,
        notification_id: PydanticObjectId,
    ) -> NotificationResponse:
        """Mark a specific notification as read with validation."""
        try:
            notification = await self.get_notification_by_id(notification_id)

            if not notification:
                raise AppException("Notification not found", status_code=404)

            updated = await self.mark_notification_as_read_db(notification)
            return NotificationResponse.model_validate(updated)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while marking notification as read",
                status_code=500,
            )

    async def mark_all_notifications_as_read(
        self,
        member_id: UUID,
    ) -> List[NotificationResponse]:
        """Mark all notifications for a member as read."""
        try:
            notifications = await self.mark_all_notifications_as_read_db(
                member_id
            )
            return [
                NotificationResponse.model_validate(notification)
                for notification in notifications
            ]
        except Exception:
            raise AppException(
                "Something went wrong while marking all notifications as read",
                status_code=500,
            )

    async def delete_notification(
        self, notification_id: PydanticObjectId
    ) -> dict:
        """Delete a notification by ID with validation."""
        try:
            notification = await self.get_notification_by_id(notification_id)

            if not notification:
                raise AppException("Notification not found", status_code=404)

            await self.delete_notification_db(notification)
            return {"detail": "Notification deleted successfully"}
        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while deleting notification",
                status_code=500,
            )

    async def create_notification(self, **kwargs) -> NotificationResponse:
        """Create a new notification with validation."""
        try:
            data = NotificationCreate(**kwargs)
            created = await self.create_notification_service(data.model_dump())

            return NotificationResponse.model_validate(created)
        except Exception:
            raise AppException(
                "Something went wrong while creating notification",
                status_code=500,
            )
