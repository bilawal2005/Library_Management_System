
from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List

from app.models.member import Member
from app.models.borrow_record import BorrowRecord
from app.schemas.member import MemberCreate, MemberUpdate
from app.utils.logger import log_action
from app.services.notification_service import create_notification
from app.repositories.member_repo import (get_members,get_member_by_id,
                                          get_member_by_email,get_member_borrow_history,
                                          create_member,update_member,deactivate_member)

def list_members_service(db: Session, skip: int = 0, limit: int = 10) -> List[Member]:
    return get_members(db,skip,limit)

def get_member_service(db: Session, member_id: int) -> Member:
    member = get_member_by_id(db,member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    borrow_history = get_member_borrow_history(db,member_id)
    member.borrow_history = borrow_history
    return member

async def register_member_service(db: Session, member: MemberCreate) -> Member:
    existing_member = get_member_by_email(db,member.email)
    if existing_member:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_member = create_member(db,member.model_dump())

    await log_action(
        action="REGISTER",
        entity_type="MEMBER",
        entity_id=new_member.id,
        details={"email": new_member.email}
    )

    return new_member

async def update_member_service(db: Session, member_id: int, member_data: MemberUpdate) -> Member:
    db_member = get_member_by_id(db,member_id)
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    
    updated_member = update_member(db,db_member,member_data.model_dump(exclude_unset=True))

    await create_notification(
        member_id=db_member.id,
        type="UPDATE",
        title="Profile Updated",
        message=f"{updated_member.name} profile has been updated successfully"
    )

    return updated_member

async def deactivate_member_service(db: Session, member_id: int)->dict:
    db_member = get_member_by_id(db,member_id)
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    
    deactivate_member(db,db_member)

    await create_notification(
        member_id=db_member.id,
        type="DEACTIVATE",
        title="Account Deactivated",
        message=f"{db_member.name} account has been deactivated"
    )

    return {"detail": "Member deactivated successfully"}