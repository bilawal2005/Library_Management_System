from typing import List, Optional
from uuid import UUID

from sqlalchemy.orm import Session, selectinload

from app.dependencies.database import get_db
from app.models.member import Member


class MemberRepository:
    def __init__(self):
        self._gen = get_db()
        self.db: Session = next(self._gen)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.db.rollback()
        try:
            next(self._gen)
        except StopIteration:
            pass

    def get_members(self, skip: int, limit: int) -> List[Member]:
        return self.db.query(Member).offset(skip).limit(limit).all()

    def get_member_by_id(self, member_id: UUID) -> Optional[Member]:
        return (
            self.db.query(Member)
            .filter(Member.id == member_id)
            .first()
        )

    def get_member_by_email(self, email: str) -> Optional[Member]:
        return (
            self.db.query(Member)
            .filter(Member.email == email)
            .first()
        )

    def get_member_with_borrow_history(self, member_id: UUID) -> Member:
        return (
            self.db.query(Member)
            .options(selectinload(Member.borrow_history))
            .filter(Member.id == member_id)
            .first()
        )

    def create_member(self, data: dict) -> Member:
        member = Member(**data, is_active=True)
        self.db.add(member)
        self.db.flush()
        return member

    def update_member(self, member: Member, data: dict) -> Member:
        for key, value in data.items():
            setattr(member, key, value)
        self.db.flush()
        return member

    def deactivate_member(self, member: Member) -> Member:
        member.is_active = False
        self.db.flush()
        return member