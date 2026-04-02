
from sqlalchemy.orm import Session
from typing import List

from app.models.category import Category
from app.schemas.category import CategoryCreate
from app.repositories.category_repo import (get_all_categories,get_category_by_id,
                                            get_category_by_name,create_category,delete_category)
from app.exception import AppException

def create_category_service(db: Session, category: CategoryCreate) -> Category:
    existing = get_category_by_name(db,category.name)
    if existing:
        raise AppException("Category already exists",status_code=400)
    return create_category(db,category.model_dump())

def get_categories_service(db: Session,skip:int,limit:int)->List[Category]:
    return get_all_categories(db,skip,limit)

def delete_category_service(db: Session, category_id: int)->dict:
    category = get_category_by_id(db,category_id)
    if not category:
        raise AppException("Category not found",status_code=404)
    delete_category(db,category)
    return {"message": "Category deleted successfully"}