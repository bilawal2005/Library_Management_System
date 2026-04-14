"""Review API endpoints for managing book reviews."""

import logging
from http import HTTPStatus
from uuid import UUID

from beanie import PydanticObjectId
from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.repositories.review_repo import ReviewRepository
from app.schemas.response import Response
from app.schemas.review import ReviewCreate, ReviewUpdate

logger = logging.getLogger(__name__)


async def get_reviews_for_book(
    book_id: UUID,
    pagination: PaginationConfig = Depends(),
    repo: ReviewRepository = Depends(),
):
    """Retrieve paginated reviews for a specific book."""
    try:
        result = await repo.get_reviews_for_book(
            book_id, pagination.skip, pagination.limit
        )

        logger.info(f"Fetched reviews for book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching reviews: {e}", exc_info=True)
        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching reviews: {e}", exc_info=True
        )
        return Response.build_error_response(
            errors="Failed to fetch reviews",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def add_review(
    book_id: UUID,
    review: ReviewCreate,
    repo: ReviewRepository = Depends(),
):
    """Add a new review for a specific book."""
    try:
        result = await repo.add_review(book_id, review)

        logger.info(f"Added review for book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.CREATED,
        )

    except AppException as e:
        logger.error(f"App error while adding review: {e}", exc_info=True)
        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while adding review: {e}", exc_info=True
        )
        return Response.build_error_response(
            errors="Failed to add review",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def update_review(
    review_id: PydanticObjectId,
    review: ReviewUpdate,
    repo: ReviewRepository = Depends(),
):
    """Update an existing review."""
    try:
        result = await repo.update_review(review_id, review)

        logger.info(f"Updated review {review_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while updating review {review_id}: {e}", exc_info=True
        )
        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while updating review {review_id}: {e}",
            exc_info=True,
        )
        return Response.build_error_response(
            errors="Failed to update review",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_review(
    review_id: PydanticObjectId,
    repo: ReviewRepository = Depends(),
):
    """Delete a specific review."""
    try:
        result = await repo.delete_review(review_id)

        logger.info(f"Deleted review {review_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while deleting review {review_id}: {e}", exc_info=True
        )
        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while deleting review {review_id}: {e}",
            exc_info=True,
        )
        return Response.build_error_response(
            errors="Failed to delete review",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def get_review_stats(
    book_id: UUID,
    repo: ReviewRepository = Depends(),
):
    try:
        result = await repo.get_review_stats(book_id)

        logger.info(f"Fetched review stats for book {book_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while fetching review stats: {e}", exc_info=True
        )
        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching review stats: {e}", exc_info=True
        )
        return Response.build_error_response(
            errors="Failed to fetch review stats",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
