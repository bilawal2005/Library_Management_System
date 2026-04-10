from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.schemas.author import AuthorCreate, AuthorUpdate
from app.services.author_service import (
    create_author_service,
    delete_author_service,
    get_author_service,
    list_authors_service,
    update_author_service,
)
from app.utils.response_handler import handle_response


@handle_response()
def list_authors(pagination: PaginationConfig = Depends()):
    return list_authors_service(pagination)


@handle_response()
def get_author(author_id: UUID):
    return get_author_service(author_id)


@handle_response(success_status=HTTPStatus.CREATED)
async def create_author(author: AuthorCreate):
    return await create_author_service(author)


@handle_response()
async def update_author(author_id: UUID, author: AuthorUpdate):
    return await update_author_service(author_id, author)


@handle_response()
async def delete_author(author_id: UUID):
    return await delete_author_service(author_id)
