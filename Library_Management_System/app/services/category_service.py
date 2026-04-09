from typing import List
from uuid import UUID

from app.exception import AppException
from app.repositories.category_repo import CategoryRepository
from app.schemas.category import CategoryCreate
from app.utils.logger import log_action


def list_categories_service(pagination) -> List:
    """List categories with pagination."""
    try:
        with CategoryRepository() as repo:
            return repo.get_all_categories(
                skip=pagination.skip,
                limit=pagination.limit
            )
    except Exception:
        raise AppException(
            "Something went wrong while fetching categories",
            status_code=500
        )


async def create_category_service(category: CategoryCreate):
    """Create a new category."""
    try:
        with CategoryRepository() as repo:
            existing = repo.get_category_by_name(category.name)
            if existing:
                raise AppException(
                    "Category already exists",
                    status_code=409
                )

            new_category = repo.create_category(
                category.model_dump()
            )

        await log_action(
            action="CREATE",
            entity_type="CATEGORY",
            entity_id=new_category.id,
            details={"name": new_category.name},
        )

        return new_category

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while creating category",
            status_code=500
        )


async def delete_category_service(category_id: UUID) -> dict:
    """Delete category."""
    try:
        with CategoryRepository() as repo:
            category = repo.get_category_by_id(category_id)
            if not category:
                raise AppException(
                    "Category not found",
                    status_code=404
                )

            repo.delete_category(category)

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
            status_code=500
        )