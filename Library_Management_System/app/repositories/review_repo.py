from typing import List, Optional
from beanie import PydanticObjectId
from datetime import datetime, timezone

from app.documents.review import Review
from app.exception import AppException


async def get_reviews_by_book(
    book_id: int,
    skip: int,
    limit: int
) -> List[Review]:
    try:
        return await Review.find(
            Review.book_id == book_id
        ).skip(skip).limit(limit).to_list()
    except Exception:
        raise AppException("Database error while fetching reviews", 500)


async def get_review_by_id(
    review_id: PydanticObjectId
) -> Optional[Review]:
    try:
        return await Review.get(review_id)
    except Exception:
        raise AppException("Database error while fetching review by id", 500)


async def create_review_in_db(
    data: dict,
    book_id: int
) -> Review:
    try:
        now = datetime.now(timezone.utc)

        review = Review(
            **data,
            book_id=book_id,
            created_at=now,
            updated_at=now,
            helpful_votes=0
        )

        await review.insert()
        return review

    except Exception:
        raise AppException("Database error while creating review", 500)


async def update_review_in_db(
    review: Review,
    data: dict
) -> Review:
    try:
        for key, value in data.items():
            setattr(review, key, value)

        review.updated_at = datetime.now(timezone.utc)

        await review.save()
        return review

    except Exception:
        raise AppException("Database error while updating review", 500)


async def delete_review_in_db(review: Review) -> None:
    try:
        await review.delete()
    except Exception:
        raise AppException("Database error while deleting review", 500)


async def get_all_reviews_by_book(book_id: int) -> List[Review]:
    try:
        return await Review.find(Review.book_id == book_id).to_list()
    except Exception:
        raise AppException("Database error while fetching all reviews", 500)