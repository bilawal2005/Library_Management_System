from fastapi import Depends
from uuid import UUID

from app.constant import PaginationConfig
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.member_service import (
    deactivate_member_service,
    get_member_service,
    list_members_service,
    register_member_service,
    update_member_service,
)


def list_members(
    pagination: PaginationConfig = Depends(),
):
    return list_members_service(pagination)


def get_member(member_id: UUID):
    return get_member_service(member_id)


async def register_member(member: MemberCreate):
    return await register_member_service(member)


async def update_member(
    member_id: UUID, member: MemberUpdate
):
    return await update_member_service(member_id, member)


async def deactivate_member(member_id: UUID):
    return await deactivate_member_service(member_id)