"""Author API endpoints for managing library authors."""

import logging
from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.exception import AppException
from app.repositories.author_repo import AuthorRepository
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.schemas.response import Response

logger = logging.getLogger(__name__)


def list_authors(
    pagination: PaginationConfig = Depends(),
    repo: AuthorRepository = Depends(),
):
    """Retrieve a paginated list of authors."""
    try:
        result = repo.list_authors(pagination)

        logger.info("Successfully fetched authors list")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error while fetching authors: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while fetching authors: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to fetch authors",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


def get_author(author_id: UUID, repo: AuthorRepository = Depends()):
    """Retrieve a specific author by ID."""
    try:
        result = repo.get_author(author_id)

        logger.info(f"Successfully fetched author {author_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(f"App error for author {author_id}: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error for author {author_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to fetch author",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def create_author(
    author: AuthorCreate, repo: AuthorRepository = Depends()
):
    """Create a new author record."""
    try:
        result = await repo.create_author(author)

        logger.info("Successfully created author")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.CREATED,
        )

    except AppException as e:
        logger.error(f"App error while creating author: {e}", exc_info=True)

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while creating author: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors="Failed to create author",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def update_author(
    author_id: UUID, author: AuthorUpdate, repo: AuthorRepository = Depends()
):
    """Update an existing author record."""
    try:
        result = await repo.update_author_by_id(author_id, author)

        logger.info(f"Successfully updated author {author_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while updating author {author_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while updating author {author_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to update author",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )


async def delete_author(author_id: UUID, repo: AuthorRepository = Depends()):
    """Delete an author record by ID."""
    try:
        result = await repo.delete_author_by_id(author_id)

        logger.info(f"Successfully deleted author {author_id}")

        return Response.build_success_response(
            data=result,
            status_code=HTTPStatus.OK,
        )

    except AppException as e:
        logger.error(
            f"App error while deleting author {author_id}: {e}", exc_info=True
        )

        return Response.build_error_response(
            errors=e.message,
            status_code=e.status_code,
        )

    except Exception as e:
        logger.error(
            f"Unexpected error while deleting author {author_id}: {e}",
            exc_info=True,
        )

        return Response.build_error_response(
            errors="Failed to delete author",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )
