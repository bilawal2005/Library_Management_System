
from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List

from app.models.category import Category
from app.schemas.category import CategoryCreate
from app.repositories.category_repo import (get_all_categories,get_category_by_id,
                                            get_category_by_name,create_category,delete_category)


def create_category_service(db: Session, category: CategoryCreate) -> Category:
    existing = get_category_by_name(db,Category.name)
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    return create_category(db,category.model_dump())

def get_categories_service(db: Session)->List[Category]:
    return get_all_categories(db)

def delete_category_service(db: Session, category_id: int)->dict:
    category = get_category_by_id(db,category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    delete_category(db,category)
    return {"message": "Category deleted successfully"}