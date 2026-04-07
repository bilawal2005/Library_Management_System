from typing import List

from fastapi import APIRouter, Depends,Query
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.schemas.category import CategoryCreate, CategoryResponse
from app.services.category_service import (
    create_category_service,
    delete_category_service,
    get_categories_service,
)
from app.constant import DEFAULT_LIMIT,DEFAULT_SKIP,MAX_LIMIT

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.post("/", response_model=CategoryResponse)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return create_category_service(db, category)


@router.get("/", response_model=List[CategoryResponse])
def list_categories(db: Session = Depends(get_db),
                    skip: int = Query(DEFAULT_SKIP, ge=0),
                    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT)):
    return get_categories_service(db,skip,limit)


@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    return delete_category_service(db, category_id)
