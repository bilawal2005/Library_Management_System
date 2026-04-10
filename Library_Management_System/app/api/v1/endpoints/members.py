from http import HTTPStatus
from uuid import UUID

from fastapi import Depends

from app.constant import PaginationConfig
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.member_service import (
    deactivate_member_service,
    get_member_service,
    list_members_service,
    register_member_service,
    update_member_service,
)
from app.utils.response_handler import handle_response


@handle_response()
def list_members(
    pagination: PaginationConfig = Depends(),
):
    return list_members_service(pagination)


@handle_response()
def get_member(member_id: UUID):
    return get_member_service(member_id)


@handle_response(success_status=HTTPStatus.CREATED)
async def register_member(member: MemberCreate):
    return await register_member_service(member)


@handle_response()
async def update_member(
    member_id: UUID,
    member: MemberUpdate,
):
    return await update_member_service(member_id, member)


@handle_response()
async def deactivate_member(member_id: UUID):
    return await deactivate_member_service(member_id)
