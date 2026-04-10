from http import HTTPStatus
from uuid import UUID
import logging

from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.schemas.response import Response
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.member_service import (
    deactivate_member_service,
    get_member_service,
    list_members_service,
    register_member_service,
    update_member_service,
)

logger = logging.getLogger(__name__)


def list_members(
    pagination: PaginationConfig = Depends(),
):
    try:
        result = list_members_service(pagination)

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
        logger.error(f"Unexpected error while listing members: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch members",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_member(member_id: UUID):
    try:
        result = get_member_service(member_id)

        logger.info(f"Successfully fetched member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching member {member_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while fetching member {member_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def register_member(member: MemberCreate):
    try:
        result = await register_member_service(member)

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
        logger.error(f"Unexpected error while registering member: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to register member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def update_member(
    member_id: UUID,
    member: MemberUpdate,
):
    try:
        result = await update_member_service(member_id, member)

        logger.info(f"Successfully updated member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while updating member {member_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while updating member {member_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to update member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def deactivate_member(member_id: UUID):
    try:
        result = await deactivate_member_service(member_id)

        logger.info(f"Successfully deactivated member {member_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while deactivating member {member_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while deactivating member {member_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to deactivate member",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )