"""Review repository module."""

from statistics import mean
from typing import List
from uuid import UUID

from beanie import PydanticObjectId

from app.documents.review import Review
from app.exception import AppException
from app.schemas.review import ReviewCreate, ReviewResponse, ReviewUpdate
from app.utils.tracing import traced_class

@traced_class
class ReviewRepository:
    """Repository for managing review database operations."""

    async def get_reviews_for_book(
        self, book_id: UUID, skip: int, limit: int
    ) -> List[ReviewResponse]:
        """Retrieve a paginated list of reviews for a specific book."""
        reviews = (
            await Review.find(Review.book_id == book_id)
            .skip(skip)
            .limit(limit)
            .to_list()
        )
        return [ReviewResponse.model_validate(review) for review in reviews]

    async def add_review(self, book_id: UUID, review: ReviewCreate) -> Review:
        """Add a new review for a book."""
        try:
            review_obj = Review(
                **review.model_dump(),
                book_id=book_id,
                helpful_votes=0,
            )
            await review_obj.insert()
            return ReviewResponse.model_validate(review_obj)

        except Exception:
            raise AppException(
                "Something went wrong while adding review",
                status_code=500,
            )

    async def update_review(
        self, review_id: PydanticObjectId, review: ReviewUpdate
    ) -> Review:
        """Update an existing review with new data."""
        try:
            existing = await Review.get(review_id)

            if not existing:
                raise AppException("Review not found", status_code=404)

            data = review.model_dump(exclude_unset=True)

            for key, value in data.items():
                setattr(existing, key, value)

            await existing.save()
            return ReviewResponse.model_validate(existing)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while updating review",
                status_code=500,
            )

    async def delete_review(self, review_id: PydanticObjectId) -> dict:
        """Delete a review by ID with validation."""
        try:
            review = await Review.get(review_id)

            if not review:
                raise AppException("Review not found", status_code=404)

            await review.delete()

            return {"message": "Review deleted successfully"}

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while deleting review",
                status_code=500,
            )

    async def get_review_stats(self, book_id: UUID) -> dict:
        """Get review statistics for a book."""
        try:
            reviews = await Review.find(Review.book_id == book_id).to_list()

            if not reviews:
                raise AppException("No reviews found", status_code=404)

            return {
                "average_rating": mean([r.rating for r in reviews]),
                "total_reviews": len(reviews),
                "helpful_votes": sum([r.helpful_votes for r in reviews]),
            }

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while fetching review stats",
                status_code=500,
            )
