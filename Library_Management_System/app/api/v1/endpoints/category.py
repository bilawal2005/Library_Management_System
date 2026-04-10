from uuid import UUID
from http import HTTPStatus
import logging

from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.schemas.response import Response
from app.schemas.category import CategoryCreate
from app.services.category_service import (
    create_category_service,
    delete_category_service,
    list_categories_service,
)

logger = logging.getLogger(__name__)


def list_categories(pagination: PaginationConfig = Depends()):
    try:
        result = list_categories_service(pagination)

        logger.info("Successfully fetched categories list")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while listing categories: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while listing categories: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to fetch categories",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def create_category(category: CategoryCreate):
    try:
        result = await create_category_service(category)

        logger.info("Successfully created category")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.CREATED,
        )

    except AppException as e:
        logger.error(f"App error while creating category: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while creating category: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to create category",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_category(category_id: UUID):
    try:
        result = await delete_category_service(category_id)

        logger.info(f"Successfully deleted category {category_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while deleting category {category_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(f"Unexpected error while deleting category {category_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors="Failed to delete category",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )