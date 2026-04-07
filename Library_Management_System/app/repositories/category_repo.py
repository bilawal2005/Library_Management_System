from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.category import Category


def get_category_by_name(db: Session, name: str) -> Optional[Category]:
        return db.query(Category).filter(Category.name == name).first()


def create_category(db: Session, data: dict) -> Category:
    category = Category(**data)
    db.add(category)
    db.flush()
    return category


def get_all_categories(db: Session, skip: int, limit: int) -> List[Category]:
    return db.query(Category).offset(skip).limit(limit).all()


def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
    return db.query(Category).filter(Category.id == category_id).first()


def delete_category(db: Session, category: Category) -> None:
    db.delete(category)
    db.flush()
