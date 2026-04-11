from typing import List, Optional
from uuid import UUID

from fastapi import Depends
from sqlalchemy.orm import Session, selectinload

from app.constant import PaginationConfig
from app.dependencies.database import get_db
from app.exception import AppException
from app.models.member import Member
from app.repositories.notification_repo import NotificationRepository
from app.schemas.member import MemberResponse
from app.utils.logger import log_action


class MemberRepository:
    def __init__(
            self, db: Session = Depends(get_db),
            notification_repo: NotificationRepository = Depends()
        ):
        self.db = db
        self.notification_repo = notification_repo

    def get_members(self, skip: int, limit: int) -> List[Member]:
        return self.db.query(Member).offset(skip).limit(limit).all()

    def get_member_by_id(self, member_id: UUID) -> Optional[Member]:
        return self.db.query(Member).filter(Member.id == member_id).first()

    def get_member_by_email(self, email: str) -> Optional[Member]:
        return self.db.query(Member).filter(Member.email == email).first()

    def get_member_with_borrow_history(
        self, member_id: UUID
    ) -> Optional[Member]:
        return (
            self.db.query(Member)
            .options(selectinload(Member.borrow_history))
            .filter(Member.id == member_id)
            .first()
        )

    def create(self, data: dict) -> Member:
        member = Member(**data, is_active=True)
        self.db.add(member)
        self.db.flush()
        return member

    def update(self, member: Member, data: dict) -> Member:
        for key, value in data.items():
            setattr(member, key, value)
        self.db.flush()
        return member

    def deactivate(self, member: Member) -> Member:
        member.is_active = False
        self.db.flush()
        return member

    def list_members(
        self, pagination: PaginationConfig
    ) -> List[MemberResponse]:
        try:
            members = self.get_members(
                skip=pagination.skip, limit=pagination.limit
            )
            return [
                MemberResponse.model_validate(member) for member in members
            ]
        except Exception:
            raise AppException(
                "Something went wrong while fetching members",
                status_code=500,
            )

    def get_member(self, member_id: UUID) -> MemberResponse:
        try:
            member = self.get_member_with_borrow_history(member_id)
            if not member:
                raise AppException("Member not found", status_code=404)
            return MemberResponse.model_validate(member)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while fetching member",
                status_code=500,
            )

    async def register_member(self, member) -> MemberResponse:
        try:
            existing = self.get_member_by_email(member.email)
            if existing:
                raise AppException("Email already registered", status_code=409)

            new_member = self.create(member.model_dump())

            await log_action(
                action="REGISTER",
                entity_type="MEMBER",
                entity_id=new_member.id,
                member_id=new_member.id,
                details={"email": new_member.email},
            )

            return MemberResponse.model_validate(new_member)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while registering member",
                status_code=500,
            )

    async def update_member_by_id(
        self, member_id: UUID, member_data
    ) -> MemberResponse:
        try:
            db_member = self.get_member_by_id(member_id)
            if not db_member:
                raise AppException("Member not found", status_code=404)

            updated = self.update(
                db_member,
                member_data.model_dump(exclude_unset=True),
            )
            await self.notification_repo.create_notification(
                member_id=db_member.id,
                notification_type="UPDATE",
                title="Profile Updated",
                message=(
                    f"{updated.name} profile has been updated successfully"
                ),
            )

            return MemberResponse.model_validate(updated)

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while updating member",
                status_code=500,
            )

    async def deactivate_member_by_id(self, member_id: UUID) -> dict:
        try:
            db_member = self.get_member_by_id(member_id)
            if not db_member:
                raise AppException("Member not found", status_code=404)

            self.deactivate(db_member)

            await self.notification_repo.create_notification(
                member_id=db_member.id,
                notification_type="DEACTIVATE",
                title="Account Deactivated",
                message=f"{db_member.name} account has been deactivated",
            )

            return {"detail": "Member deactivated successfully"}

        except AppException:
            raise
        except Exception:
            raise AppException(
                "Something went wrong while deactivating member",
                status_code=500,
            )
