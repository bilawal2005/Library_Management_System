from fastapi import Depends
from uuid import UUID

from app.constant import PaginationConfig
from app.schemas.category import CategoryCreate
from app.services.category_service import (
    create_category_service,
    delete_category_service,
    list_categories_service,
)


def list_categories(
    pagination: PaginationConfig = Depends()
):
    return list_categories_service(pagination)


async def create_category(category: CategoryCreate):
    return await create_category_service(category)


async def delete_category(category_id: UUID):
    return await delete_category_service(category_id)