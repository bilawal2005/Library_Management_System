from beanie import PydanticObjectId
from fastapi import Depends, Query
from sqlalchemy.orm import Session

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.dependencies.database import get_db
from app.schemas.review import ReviewCreate, ReviewUpdate
from app.services.review_service import (
    add_review_service,
    delete_review_service,
    get_review_stats_service,
    get_reviews_for_book_service,
    update_review_service,
)


async def get_reviews_for_book(
    book_id: int,
    skip: int = Query(DEFAULT_SKIP, ge=1, le=MAX_LIMIT),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
):
    return await get_reviews_for_book_service(book_id, skip, limit)


async def add_review(
    book_id: int, review: ReviewCreate, db: Session = Depends(get_db)
):
    return await add_review_service(db, book_id, review)


async def update_review(review_id: PydanticObjectId, review: ReviewUpdate):
    return await update_review_service(review_id, review)


async def delete_review(review_id: PydanticObjectId):
    return await delete_review_service(review_id)


async def get_review_stats(book_id: int):
    return await get_review_stats_service(book_id)
