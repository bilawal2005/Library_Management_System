from fastapi import Depends
from uuid import UUID

from app.schemas.author import AuthorCreate, AuthorUpdate
from app.constant import PaginationConfig
from app.services.author_service import (
    create_author_service,
    delete_author_service,
    get_author_service,
    list_authors_service,
    update_author_service,
)


def list_authors(
    pagination: PaginationConfig = Depends()
):
    return list_authors_service(pagination)


def get_author(author_id: UUID):
    return get_author_service(author_id)


async def create_author(author: AuthorCreate):
    return await create_author_service(author)


async def update_author(author_id: UUID, author: AuthorUpdate):
    return await update_author_service(author_id, author)


async def delete_author(author_id: UUID):
    return await delete_author_service(author_id)