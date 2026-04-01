
from typing import List
from statistics import mean
from beanie import PydanticObjectId
from sqlalchemy.orm import Session

from app.documents.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate
from app.repositories.review_repo import (
    get_reviews_by_book,
    get_review_by_id,
    create_review_in_db,
    update_review_in_db,
    delete_review_in_db,
    get_all_reviews_by_book
)
from app.repositories.book_repo import get_book_by_id
from app.exception import AppException

async def get_reviews_for_book_service(book_id: int, skip: int = 0, limit: int = 10) -> List[Review]:
    reviews = await get_reviews_by_book(book_id,skip,limit)
    if not reviews:
        raise AppException("No reviews found for this book",status_code=404)
    return reviews

async def add_review_service(db:Session,book_id: int, review: ReviewCreate) -> Review:
    book=get_book_by_id(db,book_id)
    if not book:
        raise AppException("Book not found",status_code=404)
    return await create_review_in_db(review.model_dump(),book_id)

async def update_review_service(review_id: PydanticObjectId, review: ReviewUpdate) -> Review:
    existing_review = await get_review_by_id(review_id)
    if not existing_review:
        raise AppException("Review not found",status_code=404)
    
    return await update_review_in_db(existing_review,review.model_dump(exclude_unset=True))

async def delete_review_service(review_id: PydanticObjectId)->dict:
    review = await get_review_by_id(review_id)
    if not review:
        raise AppException("Review not found",status_code=404)
    await delete_review_in_db(review)
    return {"detail": "Review deleted successfully"}

async def get_review_stats_service(book_id: int)->dict:
    reviews = await get_all_reviews_by_book(book_id)
    if not reviews:
        raise AppException("No reviews found for this book",status_code=404)
    average_rating = mean([review.rating for review in reviews]) if reviews else 0
    total_reviews = len(reviews)
    helpful_votes = sum([review.helpful_votes for review in reviews])
    return {
        "average_rating": average_rating,
        "total_reviews": total_reviews,
        "helpful_votes": helpful_votes,
    }