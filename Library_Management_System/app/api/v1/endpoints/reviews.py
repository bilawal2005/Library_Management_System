
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from beanie import PydanticObjectId

from app.dependencies.database import get_db
from app.documents.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate, ReviewResponse
from statistics import mean

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.get("/books/{book_id}/reviews", response_model=List[ReviewResponse])
async def get_reviews_for_book(book_id: int, skip: int = 0, limit: int = 10):
    reviews = await Review.find(Review.book_id == book_id).skip(skip).limit(limit).to_list()

    if not reviews:
        raise HTTPException(status_code=404, detail="No reviews found for this book")

    return reviews


@router.post("/books/{book_id}/reviews", response_model=ReviewResponse)
async def add_review(book_id: int, review: ReviewCreate):
    new_review = Review(**review.model_dump(), book_id=book_id)
    
    await new_review.save()

    return new_review


@router.put("/reviews/{review_id}", response_model=ReviewResponse)
async def update_review(review_id:PydanticObjectId , review: ReviewUpdate):
    existing_review = await Review.get(review_id)

    if not existing_review:
        raise HTTPException(status_code=404, detail="Review not found")

    updated_fields = review.model_dump(exclude_unset=True)
    for key, value in updated_fields.items():
        setattr(existing_review, key, value)

    await existing_review.save()

    return existing_review

@router.delete("/reviews/{review_id}")
async def delete_review(review_id: str):
    review_to_delete = await Review.get(review_id)

    if not review_to_delete:
        raise HTTPException(status_code=404, detail="Review not found")

    await review_to_delete.delete()
    return {"detail": "Review deleted successfully"}


@router.get("/books/{book_id}/reviews/stats")
async def get_review_stats(book_id: PydanticObjectId):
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