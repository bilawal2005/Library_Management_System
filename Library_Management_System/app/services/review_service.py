
from typing import List
from statistics import mean
from beanie import PydanticObjectId
from fastapi import HTTPException

from app.documents.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate

async def get_reviews_for_book_service(book_id: int, skip: int = 0, limit: int = 10) -> List[Review]:
    reviews = await Review.find(Review.book_id == book_id).skip(skip).limit(limit).to_list()
    if not reviews:
        raise HTTPException(status_code=404, detail="No reviews found for this book")
    return reviews

async def add_review_service(book_id: int, review: ReviewCreate) -> Review:
    new_review = Review(**review.model_dump(), book_id=book_id)
    await new_review.save()
    return new_review

async def update_review_service(review_id: PydanticObjectId, review: ReviewUpdate) -> Review:
    existing_review = await Review.get(review_id)
    if not existing_review:
        raise HTTPException(status_code=404, detail="Review not found")
    updated_fields = review.model_dump(exclude_unset=True)
    for key, value in updated_fields.items():
        setattr(existing_review, key, value)
    await existing_review.save()
    return existing_review

async def delete_review_service(review_id: PydanticObjectId)->dict:
    review_to_delete = await Review.get(review_id)
    if not review_to_delete:
        raise HTTPException(status_code=404, detail="Review not found")
    await review_to_delete.delete()
    return {"detail": "Review deleted successfully"}

async def get_review_stats_service(book_id: int)->dict:
    reviews = await Review.find(Review.book_id == book_id).to_list()
    if not reviews:
        raise HTTPException(status_code=404, detail="No reviews found for this book")
    average_rating = mean([review.rating for review in reviews]) if reviews else 0
    total_reviews = len(reviews)
    helpful_votes = sum([review.helpful_votes for review in reviews])
    return {
        "average_rating": average_rating,
        "total_reviews": total_reviews,
        "helpful_votes": helpful_votes,
    }