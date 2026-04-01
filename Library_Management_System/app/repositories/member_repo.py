
from sqlalchemy.orm import Session
from typing import List, Optional

from app.models.member import Member
from app.models.borrow_record import BorrowRecord


def get_members(db: Session, skip: int, limit: int) -> List[Member]:
    return db.query(Member).offset(skip).limit(limit).all()

def get_member_by_id(db: Session, member_id: int) -> Optional[Member]:
    return db.query(Member).filter(Member.id == member_id).first()

def get_member_by_email(db: Session, email: str) -> Optional[Member]:
    return db.query(Member).filter(Member.email == email).first()

def get_member_borrow_history(db: Session, member_id: int) -> List[BorrowRecord]:
    return db.query(BorrowRecord).filter(BorrowRecord.member_id == member_id).all()

def create_member(db: Session, data: dict) -> Member:
    member = Member(**data,is_active=True)
    db.add(member)
    db.commit()
    db.refresh(member)
    return member

def update_member(db: Session, member: Member, data: dict) -> Member:
    for key, value in data.items():
        setattr(member, key, value)

    db.commit()
    db.refresh(member)
    return member


def deactivate_member(db: Session, member: Member) -> Member:
    member.is_active = False
    db.commit()
    db.refresh(member)
    return member