
from typing import List, Optional
from beanie import PydanticObjectId
from app.documents.review import Review


async def get_reviews_by_book(book_id: int,skip: int=0,limit: int=10)->List[Review]:
    return await Review.find(Review.book_id==book_id).skip(skip).limit(limit).to_list()


async def get_review_by_id(review_id: PydanticObjectId)->Optional[Review]:
    return await Review.get(review_id)


async def create_review_in_db(data: dict,book_id: int)-> Review:
    review = Review(**data,book_id=book_id)
    await review.insert()
    return review


async def update_review_in_db(review: Review, data: dict) -> Review:
    for key, value in data.items():
        setattr(review,key,value)
    await review.save()
    return review


async def delete_review_in_db(review: Review) -> None:
    await review.delete()


async def get_all_reviews_by_book(book_id: int) -> List[Review]:
    return await Review.find(Review.book_id==book_id).to_list()