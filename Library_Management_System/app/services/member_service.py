
from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List

from app.models.member import Member
from app.models.borrow_record import BorrowRecord
from app.schemas.member import MemberCreate, MemberUpdate
from app.utils.logger import log_action
from app.services.notification_service import create_notification

def list_members_service(db: Session, skip: int = 0, limit: int = 10) -> List[Member]:
    return db.query(Member).offset(skip).limit(limit).all()

def get_member_service(db: Session, member_id: int) -> Member:
    member = db.query(Member).filter(Member.id == member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    borrow_history = db.query(BorrowRecord).filter(BorrowRecord.member_id == member_id).all()
    member.borrow_history = borrow_history
    return member

async def register_member_service(db: Session, member: MemberCreate) -> Member:
    existing_member = db.query(Member).filter(Member.email == member.email).first()
    if existing_member:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_member = Member(**member.model_dump())

    await log_action(
        action="REGISTER",
        entity_type="MEMBER",
        entity_id=new_member.id,
        details={"email": new_member.email}
    )
    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member

async def update_member_service(db: Session, member_id: int, member_data: MemberUpdate) -> Member:
    db_member = db.query(Member).filter(Member.id == member_id).first()
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    for key, value in member_data.model_dump(exclude_unset=True).items():
        setattr(db_member, key, value)
    db.commit()
    db.refresh(db_member)

    await create_notification(
        member_id=db_member.id,
        type="UPDATE",
        title="Profile Updated",
        message=f"{db_member.name} profile has been updated successfully"
    )

    return db_member

async def deactivate_member_service(db: Session, member_id: int)->dict:
    db_member = db.query(Member).filter(Member.id == member_id).first()
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    db_member.is_active = False
    db.commit()
    db.refresh(db_member)

    await create_notification(
        member_id=db_member.id,
        type="DEACTIVATE",
        title="Account Deactivated",
        message=f"{db_member.name} account has been deactivated"
    )

    return {"detail": "Member deactivated successfully"}