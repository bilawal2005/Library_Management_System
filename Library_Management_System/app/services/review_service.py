from statistics import mean
from typing import List
from uuid import UUID

from beanie import PydanticObjectId

from app.documents.review import Review
from app.exception import AppException, handle_exceptions
from app.repositories.book_repo import BookRepository
from app.repositories.review_repo import (
    create_review_in_db,
    delete_review_in_db,
    get_all_reviews_by_book,
    get_review_by_id,
    get_reviews_by_book,
    update_review_in_db,
)
from app.schemas.review import ReviewCreate, ReviewUpdate,ReviewStatsResponse


@handle_exceptions("fetching reviews")
async def get_reviews_for_book_service(
    book_id: UUID, skip: int = 0, limit: int = 10
) -> List[Review]:
    return await get_reviews_by_book(book_id, skip, limit)


@handle_exceptions("adding review")
async def add_review_service(
    book_id: UUID, review: ReviewCreate
) -> Review:
    
    with BookRepository() as repo:
        book = repo.get_by_id(book_id)    
    if not book:
        raise AppException("Book not found", status_code=404)

    return await create_review_in_db(review.model_dump(), book_id)


@handle_exceptions("updating review")
async def update_review_service(
    review_id: PydanticObjectId, review: ReviewUpdate
) -> Review:
    existing_review = await get_review_by_id(review_id)

    if not existing_review:
        raise AppException("Review not found", status_code=404)

    return await update_review_in_db(
        existing_review, review.model_dump(exclude_unset=True)
    )


@handle_exceptions("deleting review")
async def delete_review_service(review_id: PydanticObjectId) -> dict:
    review = await get_review_by_id(review_id)

    if not review:
        raise AppException("Review not found", status_code=404)

    await delete_review_in_db(review)
    return {"detail": "Review deleted successfully"}


@handle_exceptions("fetching review stats")
async def get_review_stats_service(book_id: UUID) -> dict:
    reviews = await get_all_reviews_by_book(book_id)

    if not reviews:
        raise AppException("No reviews found for this book", status_code=404)

    average_rating = mean([review.rating for review in reviews])
    total_reviews = len(reviews)
    helpful_votes = sum([review.helpful_votes for review in reviews])

    return ReviewStatsResponse(
        average_rating= average_rating,
        total_reviews= total_reviews,
        helpful_votes= helpful_votes,
    )
