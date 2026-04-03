from sqlalchemy.orm import Session
from typing import List, Optional
from sqlalchemy.exc import SQLAlchemyError

from app.models.member import Member
from app.models.borrow_record import BorrowRecord
from app.exception import AppException


def get_members(db: Session, skip: int, limit: int) -> List[Member]:
    try:
        return db.query(Member).offset(skip).limit(limit).all()
    except SQLAlchemyError:
        raise AppException("Database error while fetching members", 500)


def get_member_by_id(db: Session, member_id: int) -> Optional[Member]:
    try:
        return db.query(Member).filter(Member.id == member_id).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching member by id", 500)


def get_member_by_email(db: Session, email: str) -> Optional[Member]:
    try:
        return db.query(Member).filter(Member.email == email).first()
    except SQLAlchemyError:
        raise AppException("Database error while fetching member by email", 500)


def get_member_borrow_history(db: Session, member_id: int) -> List[BorrowRecord]:
    try:
        return db.query(BorrowRecord).filter(
            BorrowRecord.member_id == member_id
        ).all()
    except SQLAlchemyError:
        raise AppException("Database error while fetching borrow history", 500)


def create_member(db: Session, data: dict) -> Member:
    try:
        member = Member(**data, is_active=True)
        db.add(member)
        db.commit()
        db.refresh(member)
        return member
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while creating member", 500)


def update_member(db: Session, member: Member, data: dict) -> Member:
    try:
        for key, value in data.items():
            setattr(member, key, value)

        db.commit()
        db.refresh(member)
        return member
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while updating member", 500)


def deactivate_member(db: Session, member: Member) -> Member:
    try:
        member.is_active = False
        db.commit()
        db.refresh(member)
        return member
    except SQLAlchemyError:
        db.rollback()
        raise AppException("Database error while deactivating member", 500)