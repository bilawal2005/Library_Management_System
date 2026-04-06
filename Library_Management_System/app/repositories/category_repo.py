from typing import List, Optional

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.category import Category


def get_category_by_name(db: Session, name: str) -> Optional[Category]:
    try:
        return db.query(Category).filter(Category.name == name).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching category by name", 500)


def create_category(db: Session, data: dict) -> Category:
    try:
        category = Category(**data)
        db.add(category)
        db.commit()
        db.refresh(category)
        return category
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while creating category", 500)


def get_all_categories(db: Session, skip: int, limit: int) -> List[Category]:
    try:
        return db.query(Category).offset(skip).limit(limit).all()
    except SQLAlchemyError:
        raise AppException("Database error while fetching categories", 500)


def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
    try:
        return db.query(Category).filter(Category.id == category_id).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching category by id", 500)


def delete_category(db: Session, category: Category) -> None:
    try:
        db.delete(category)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while deleting category", 500)
