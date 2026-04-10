from http import HTTPStatus
from uuid import UUID

from beanie import PydanticObjectId
from fastapi import Depends

from app.constant import PaginationConfig
from app.schemas.review import ReviewCreate, ReviewUpdate
from app.services.review_service import (
    add_review_service,
    delete_review_service,
    get_review_stats_service,
    get_reviews_for_book_service,
    update_review_service,
)
from app.utils.response_handler import handle_response


@handle_response()
async def get_reviews_for_book(
    book_id: UUID,
    pagination: PaginationConfig = Depends(),
):
    return await get_reviews_for_book_service(
        book_id, pagination.skip, pagination.limit
    )


@handle_response(success_status=HTTPStatus.CREATED)
async def add_review(book_id: UUID, review: ReviewCreate):
    return await add_review_service(book_id, review)


@handle_response()
async def update_review(review_id: PydanticObjectId, review: ReviewUpdate):
    return await update_review_service(review_id, review)


@handle_response()
async def delete_review(review_id: PydanticObjectId):
    return await delete_review_service(review_id)


@handle_response()
async def get_review_stats(book_id: UUID):
    return await get_review_stats_service(book_id)
