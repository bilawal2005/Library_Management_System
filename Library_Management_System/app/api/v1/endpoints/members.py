"""Member API endpoints for managing library members."""

import logging
from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.repositories.member_repo import MemberRepository
from app.schemas.member import MemberCreate, MemberUpdate
from app.schemas.response import Response

logger = logging.getLogger(__name__)


def list_members(
    pagination: PaginationConfig = Depends(),
    repo: MemberRepository = Depends(),
):
    """Retrieve a paginated list of library members."""
    try:
        result = repo.list_members(pagination)

        logger.info("Successfully fetched members list")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while listing members: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while listing members: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to fetch members",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_member(member_id: UUID, repo: MemberRepository = Depends()):
    """Retrieve a specific member by ID."""
    try:
        result = repo.get_member(member_id)

        logger.info(f"Successfully fetched member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching member {member_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching member {member_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to fetch member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def register_member(
    member: MemberCreate, repo: MemberRepository = Depends()
):
    """Register a new library member."""
    try:
        result = await repo.register_member(member)

        logger.info("Successfully registered member")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.CREATED,
        )

    except AppException as e:
        logger.error(f"App error while registering member: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while registering member: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to register member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def update_member(
    member_id: UUID, member: MemberUpdate, repo: MemberRepository = Depends()
):
    """Update an existing member's information."""
    try:
        result = await repo.update_member_by_id(member_id, member)

        logger.info(f"Successfully updated member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while updating member {member_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while updating member {member_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to update member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def deactivate_member(
    member_id: UUID, repo: MemberRepository = Depends()
):
    """Deactivate a library member account."""
    try:
        result = await repo.deactivate_member_by_id(member_id)

        logger.info(f"Successfully deactivated member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while deactivating member {member_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while deactivating member {member_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to deactivate member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
