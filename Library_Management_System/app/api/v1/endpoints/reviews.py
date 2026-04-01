
from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from typing import List
from beanie import PydanticObjectId

from app.services.review_service import (get_reviews_for_book_service,add_review_service,
                                         update_review_service,delete_review_service,
                                         get_review_stats_service)
from app.schemas.review import ReviewCreate, ReviewUpdate, ReviewResponse
from app.dependencies.database import get_db

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.get("/books/{book_id}/reviews", response_model=List[ReviewResponse])
async def get_reviews_for_book(book_id: int, skip: int = 0, limit: int = 10):
    return get_reviews_for_book_service(book_id,skip,limit)


@router.post("/books/{book_id}/reviews", response_model=ReviewResponse)
async def add_review(book_id: int, review: ReviewCreate,db:Session=Depends(get_db)):
    return add_review_service(db,book_id,review)


@router.put("/reviews/{review_id}", response_model=ReviewResponse)
async def update_review(review_id:PydanticObjectId , review: ReviewUpdate):
    return update_review_service(review_id,review)

@router.delete("/reviews/{review_id}")
async def delete_review(review_id: PydanticObjectId):
    return delete_review_service(review_id)


@router.get("/books/{book_id}/reviews/stats")
async def get_review_stats(book_id: int):
    return get_review_stats_service(book_id)