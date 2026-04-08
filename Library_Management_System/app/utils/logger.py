from typing import Dict, Optional

from app.documents.activity_log import ActivityLog


import logging

logger = logging.getLogger(__name__)


async def log_action(
    action: str,
    entity_type: str,
    entity_id: int,
    member_id: Optional[int] = None,
    details: Optional[Dict] = None,
):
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
