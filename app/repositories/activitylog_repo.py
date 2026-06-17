"""Activity log repository."""

from typing import List

from app.documents.activity_log import ActivityLog
from app.exception import AppException
from app.schemas.activitylog import (
    ActivityLogRequest,
    ActivityLogResponse,
    BookActivityLogRequest,
    MemberActivityLogRequest,
)
from app.utils.tracing import traced_class

@traced_class
class ActivityLogRepository:
    """Repository for activity log operations."""

    async def get_activity_logs(
        self, request: ActivityLogRequest
    ) -> List[ActivityLogResponse]:
        """Get activity logs based on filters."""
        try:
            conditions = []

            if request.action:
                conditions.append(ActivityLog.action == request.action)

            if request.entity_type:
                conditions.append(
                    ActivityLog.entity_type == request.entity_type
                )

            if request.entity_id is not None:
                conditions.append(ActivityLog.entity_id == request.entity_id)

            if request.member_id is not None:
                conditions.append(ActivityLog.member_id == request.member_id)

            if request.start_date:
                conditions.append(ActivityLog.timestamp >= request.start_date)

            if request.end_date:
                conditions.append(ActivityLog.timestamp <= request.end_date)

            logs = await (
                ActivityLog.find(*conditions)
                .skip(request.pagination.skip)
                .limit(request.pagination.limit)
                .to_list()
            )
            return [ActivityLogResponse.model_validate(log) for log in logs]

        except Exception:
            raise AppException(
                "Something went wrong while fetching activity logs",
                status_code=500,
            )

    async def get_member_activity_logs(
        self, request: MemberActivityLogRequest
    ) -> List[ActivityLog]:
        """Get activity logs for a specific member."""
        try:
            logs = await (
                ActivityLog.find(ActivityLog.member_id == request.member_id)
                .skip(request.pagination.skip)
                .limit(request.pagination.limit)
                .to_list()
            )
            return [ActivityLogResponse.model_validate(log) for log in logs]

        except Exception:
            raise AppException(
                "Something went wrong while fetching member activity logs",
                status_code=500,
            )

    async def get_book_activity_logs(
        self, request: BookActivityLogRequest
    ) -> List[ActivityLog]:
        """Get activity logs for a specific book."""
        try:
            logs = await (
                ActivityLog.find(
                    ActivityLog.entity_type == "BOOK",
                    ActivityLog.entity_id == request.book_id,
                )
                .skip(request.pagination.skip)
                .limit(request.pagination.limit)
                .to_list()
            )
            return [ActivityLogResponse.model_validate(log) for log in logs]

        except Exception:
            raise AppException(
                "Something went wrong while fetching book activity logs",
                status_code=500,
            )
