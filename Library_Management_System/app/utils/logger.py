"""Logging utilities."""

import logging
from typing import Dict, Optional
from uuid import UUID

from app.documents.activity_log import ActivityLog

logger = logging.getLogger(__name__)


async def log_action(
    action: str,
    entity_type: str,
    entity_id: UUID,
    member_id: Optional[UUID] = None,
    details: Optional[Dict] = None,
):
    """Log an action to the activity log."""
    try:
        log = ActivityLog(
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            member_id=member_id,
            details=details,
        )
        await log.insert()
    except Exception:
        logger.exception("Failed to write activity log")
