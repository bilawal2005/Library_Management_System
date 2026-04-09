from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.models.category import Category


class CategoryRepository:
    def __init__(self):
        self._gen = get_db()
        self.db: Session = next(self._gen)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        try:
            next(self._gen)
        except StopIteration:
            pass

    def get_category_by_name(self, name: str) -> Optional[Category]:
        return (
            self.db.query(Category)
            .filter(Category.name == name)
            .first()
        )

    def create_category(self, data: dict) -> Category:
        category = Category(**data)
        self.db.add(category)
        self.db.flush()
        return category

    def get_all_categories(self, skip: int, limit: int) -> List[Category]:
        return (
            self.db.query(Category)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_category_by_id(self, category_id: UUID) -> Optional[Category]:
        return (
            self.db.query(Category)
            .filter(Category.id == category_id)
            .first()
        )

    def delete_category(self, category: Category) -> None:
        self.db.delete(category)
        self.db.flush()