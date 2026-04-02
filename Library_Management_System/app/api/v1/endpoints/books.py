
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.dependencies.database import get_db
from app.services.book_service import (list_books_service,get_book_service,
                                       create_book_service,update_book_service,
                                       delete_book_service,search_books_service)
from app.schemas.book import BookCreate, BookUpdate, BookResponse
from app.constant import DEFAULT_LIMIT,DEFAULT_SKIP,MAX_LIMIT

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/search", response_model=List[BookResponse])
def search_books(title:Optional[str]=None,author:Optional[str]=None,
                 isbn:Optional[str]=None,
                 skip: int = Query(DEFAULT_SKIP, ge=0),
                 limit: int = Query(DEFAULT_LIMIT, ge=1,le=MAX_LIMIT),
                 db:Session=Depends(get_db)):
    return search_books_service(db,skip,limit,title,author,isbn)

@router.get("/",response_model=List[BookResponse])
def list_books(author_id: Optional[int] =None,category_id:Optional[int] = None,
               db: Session = Depends(get_db),
               skip:int=Query(DEFAULT_SKIP,ge=0),
               limit:int=Query(DEFAULT_LIMIT,ge=1,le=MAX_LIMIT)):
    return list_books_service(skip,limit,db,author_id,category_id)


@router.get("/{id}", response_model=BookResponse)
def get_book(id: int, db: Session = Depends(get_db)):
    return get_book_service(db,id)

@router.post("/", response_model=BookResponse)
async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return await create_book_service(db,book)


@router.put("/{id}", response_model=BookResponse)
async def update_book(id: int, book: BookUpdate, db: Session = Depends(get_db)):
    return await update_book_service(db,id,book)


@router.delete("/{id}")
async def delete_book(id: int, db: Session = Depends(get_db)):
    return await delete_book_service(db,id)

