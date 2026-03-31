
from sqlalchemy.orm import Session
from fastapi import HTTPException,Query

from app.models.author import Author
from app.models.book import Book
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.utils.logger import log_action
from app.services.notification_service import create_notification
from app.constant import DEFAULT_LIMIT,DEFAULT_SKIP,MAX_LIMIT

async def create_author_helper(db: Session, author: AuthorCreate) -> Author:
    existing = db.query(Author).filter(Author.email == author.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already exists")
    new_author = Author(**author.model_dump())

    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    await log_action(
        action="CREATE",
        entity_type="AUTHOR",
        entity_id=new_author.id,
        member_id=new_author.id,
        details={"name": new_author.name}
    )

    return new_author

def get_authors_helper(db: Session,skip:int =Query(DEFAULT_SKIP,ge=0),limit:int=Query(DEFAULT_LIMIT,ge=1,le=MAX_LIMIT)):
    return db.query(Author).offset(skip).limit(limit).all()

def get_author_helper(db: Session, author_id: int):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author

async def update_author_helper(db: Session, author_id: int, data: AuthorUpdate):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(author, key, value)

    await log_action(
        action="UPDATE",
        entity_type="AUTHOR",
        entity_id=author.id,
        details={"updated_fields": list(data.model_dump(exclude_unset=True).keys())}
    )
    db.commit()
    db.refresh(author)

    return author

async def delete_author_helper(db: Session, author_id: int):
    author = db.query(Author).filter(Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    
    book_count = db.query(Book).filter(Book.author_id == author_id).count()
    if book_count > 0:
        raise HTTPException(
            status_code=409, 
            detail=f"Author cannot be deleted: {book_count} book(s) reference this author."
        )
    
    await create_notification(
        member_id=author.id,
        type="AUTHOR",
        title="Author Deleted",
        message=f"Author '{author.name}' is deleted",
        metadata={"Author_id": author.id}
    )
    db.delete(author)
    db.commit()
    return {"message": "Author deleted successfully"}