
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.services.category_service import (create_category_service,
                                           get_categories_service,delete_category_service)
from app.schemas.category import CategoryCreate, CategoryResponse
from app.dependencies.database import get_db

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryResponse)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return create_category_service(db,category)

@router.get("/", response_model=List[CategoryResponse])
def list_categories(db: Session = Depends(get_db)):
    return get_categories_service(db)


@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    return delete_category_service(db,category_id)