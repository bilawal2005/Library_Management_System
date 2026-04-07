from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.dependencies.database import get_db
from app.schemas.author import AuthorCreate, AuthorResponse, AuthorUpdate
from app.services.author_service import (
    create_author_helper,
    delete_author_helper,
    get_author_helper,
    get_authors_helper,
    update_author_helper,
)

router = APIRouter(prefix="/authors", tags=["Authors"])


@router.post("/", response_model=AuthorResponse)
async def create_author(author: AuthorCreate, db: Session = Depends(get_db)):
    return await create_author_helper(db, author)


@router.get("/", response_model=List[AuthorResponse])
def get_authors(
    db: Session = Depends(get_db),
    skip: int = Query(DEFAULT_SKIP, ge=0),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
):
    return get_authors_helper(db, skip, limit)


@router.get("/{author_id}", response_model=AuthorResponse)
def get_author(author_id: int, db: Session = Depends(get_db)):
    return get_author_helper(db, author_id)


@router.put("/{author_id}", response_model=AuthorResponse)
async def update_author(
    author_id: int, data: AuthorUpdate, db: Session = Depends(get_db)
):
    return await update_author_helper(db, author_id, data)


@router.delete("/{author_id}",response_model=dict)
async def delete_author(author_id: int, db: Session = Depends(get_db)):
    return await delete_author_helper(db, author_id)
