
from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List

from app.models.category import Category
from app.schemas.category import CategoryCreate

def create_category_service(db: Session, category: CategoryCreate) -> Category:
    existing = db.query(Category).filter(Category.name == category.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Category already exists")
    new_category = Category(**category.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

def get_categories_service(db: Session) -> List[Category]:
    return db.query(Category).all()

def delete_category_service(db: Session, category_id: int)->dict:
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully"}