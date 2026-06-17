"""Category repository module."""

from typing import List, Optional
from uuid import UUID

from fastapi import Depends
from sqlalchemy.orm import Session

from app.constant import PaginationConfig
from app.dependencies.database import get_db
from app.exception import AppException
from app.models.category import Category
from app.schemas.category import CategoryResponse
from app.utils.logger import log_action
from app.utils.tracing import traced_class

@traced_class
class CategoryRepository:
    """Repository for managing category database operations."""

    def __init__(self, db: Session = Depends(get_db)):
        """Initialize the CategoryRepository with a database session."""
        self.db = db

    def get_category_by_name(self, name: str) -> Optional[Category]:
        """Retrieve a category by name."""
        return self.db.query(Category).filter(Category.name == name).first()

    def create(self, data: dict) -> Category:
        """Create a new category in the database."""
        category = Category(**data)
        self.db.add(category)
        self.db.flush()
        return category

    def get_all_categories(self, skip: int, limit: int) -> List[Category]:
        """Retrieve a paginated list of all categories."""
        return self.db.query(Category).offset(skip).limit(limit).all()

    def get_category_by_id(self, category_id: UUID) -> Optional[Category]:
        """Retrieve a category by ID."""
        return (
            self.db.query(Category).filter(Category.id == category_id).first()
        )

    def delete(self, category: Category) -> None:
        """Delete a category from the database."""
        self.db.delete(category)
        self.db.flush()

    def list_categories(
        self, pagination: PaginationConfig
    ) -> List[CategoryResponse]:
        """Retrieve a paginated list of categories with validation."""
        try:
            categories = self.get_all_categories(
                skip=pagination.skip, limit=pagination.limit
            )
            return [
                CategoryResponse.model_validate(category)
                for category in categories
            ]
        except Exception:
            raise AppException(
                "Something went wrong while fetching categories",
                status_code=500,
            )

    async def create_category(self, category) -> CategoryResponse:
        """Create a new category with validation and logging."""
        try:
            existing = self.get_category_by_name(category.name)
            if existing:
                raise AppException("Category already exists", status_code=409)

            new_category = self.create(category.model_dump())

            await log_action(
                action="CREATE",
                entity_type="CATEGORY",
                entity_id=new_category.id,
                details={"name": new_category.name},
            )

            return CategoryResponse.model_validate(new_category)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while creating category",
                status_code=500,
            )

    async def delete_category_by_id(self, category_id: UUID) -> dict:
        """Delete a category by ID with logging."""
        try:
            category = self.get_category_by_id(category_id)
            if not category:
                raise AppException("Category not found", status_code=404)

            self.delete(category)

            await log_action(
                action="DELETE",
                entity_type="CATEGORY",
                entity_id=category_id,
                details={"message": "Category deleted"},
            )

            return {"detail": "Category deleted successfully"}

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while deleting category",
                status_code=500,
            )
