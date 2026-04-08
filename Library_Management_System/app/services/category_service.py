from typing import List

from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.category import Category
from app.repositories.category_repo import (
    create_category,
    delete_category,
    get_all_categories,
    get_category_by_id,
    get_category_by_name,
)
from app.schemas.category import CategoryCreate


def create_category_service(db: Session, category: CategoryCreate) -> Category:
    try:
        existing = get_category_by_name(db, category.name)
        if existing:
            raise AppException("Category already exists", status_code=400)

        return create_category(db, category.model_dump())

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while creating category", 500)


def get_categories_service(
    db: Session, skip: int, limit: int
) -> List[Category]:
    try:
        return get_all_categories(db, skip, limit)
    except Exception:
        raise AppException(
            "Something went wrong while fetching categories", 500
        )


def delete_category_service(db: Session, category_id: int) -> dict:
    try:
        category = get_category_by_id(db, category_id)
        if not category:
            raise AppException("Category not found", status_code=404)

        delete_category(db, category)
        return {"message": "Category deleted successfully"}

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while deleting category", 500)
