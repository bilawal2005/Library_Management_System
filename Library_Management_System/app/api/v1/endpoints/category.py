from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.schemas.category import CategoryCreate
from app.services.category_service import (
    create_category_service,
    delete_category_service,
    list_categories_service,
)
from app.utils.response_handler import handle_response


@handle_response()
def list_categories(pagination: PaginationConfig = Depends()):
    return list_categories_service(pagination)


@handle_response(success_status=HTTPStatus.CREATED)
async def create_category(category: CategoryCreate):
    return await create_category_service(category)


@handle_response()
async def delete_category(category_id: UUID):
    return await delete_category_service(category_id)
