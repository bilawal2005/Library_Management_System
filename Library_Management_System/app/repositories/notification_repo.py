from typing import List, Optional
from uuid import UUID

from beanie import PydanticObjectId

from app.documents.notification import Notification
from app.exception import AppException
from app.schemas.notification import NotificationCreate, NotificationResponse


class NotificationRepository:
    async def get_notifications_by_member(
        self, member_id: UUID, skip: int, limit: int
    ) -> List[Notification]:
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
        return await Notification.get(notification_id)

    async def create_notification_service(self, data: dict) -> Notification:
        notification = Notification(**data)
        await notification.insert()
        return notification

    async def mark_notification_as_read_db(
        self,
        notification: Notification,
    ) -> Notification:
        notification.is_read = True
        await notification.save()
        return notification

    async def mark_all_notifications_as_read_db(
        self,
        member_id: UUID,
    ) -> List[Notification]:

        await Notification.find(
            {"member_id": member_id, "is_read": False}
        ).update({"$set": {"is_read": True}})

        return await Notification.find({"member_id": member_id}).to_list()

    async def delete_notification_db(self, notification: Notification):
        await notification.delete()

    async def get_member_notifications(
        self, member_id: UUID, skip: int, limit: int
    ) -> List[NotificationResponse]:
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
        try:
            data = NotificationCreate(**kwargs)
            created = await self.create_notification_service(data.model_dump())

            return NotificationResponse.model_validate(created)
        except Exception:
            raise AppException(
                "Something went wrong while creating notification",
                status_code=500,
            )
