from fastapi import Depends, Query
from sqlalchemy.orm import Session

from app.constant import DEFAULT_LIMIT, DEFAULT_SKIP, MAX_LIMIT
from app.dependencies.database import get_db
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.member_service import (
    deactivate_member_service,
    get_member_service,
    list_members_service,
    register_member_service,
    update_member_service,
)


def list_members(
    skip: int = Query(DEFAULT_SKIP, ge=0, le=MAX_LIMIT),
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
    db: Session = Depends(get_db),
):

    return list_members_service(db, skip, limit)


def get_member(member_id: int, db: Session = Depends(get_db)):
    return get_member_service(db, member_id)


async def register_member(member: MemberCreate, db: Session = Depends(get_db)):
    return await register_member_service(db, member)


async def update_member(
    member_id: int, member: MemberUpdate, db: Session = Depends(get_db)
):
    return await update_member_service(db, member_id, member)


async def deactivate_member(member_id: int, db: Session = Depends(get_db)):
    return await deactivate_member_service(db, member_id)
