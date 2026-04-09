from typing import List
from uuid import UUID

from app.exception import AppException
from app.repositories.member_repo import MemberRepository
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.notification_service import create_notification
from app.utils.logger import log_action


def list_members_service(pagination) -> List:
    """List members."""
    try:
        with MemberRepository() as repo:
            return repo.get_members(
                skip=pagination.skip,
                limit=pagination.limit
            )
    except Exception:
        raise AppException(
            "Something went wrong while fetching members",
            status_code=500
        )


def get_member_service(member_id: UUID):
    """Get member with borrow history."""
    try:
        with MemberRepository() as repo:
            member = repo.get_member_with_borrow_history(member_id)
            if not member:
                raise AppException("Member not found", status_code=404)

            return member

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while fetching member",
            status_code=500
        )


async def register_member_service(member: MemberCreate):
    """Register new member."""
    try:
        with MemberRepository() as repo:
            existing = repo.get_member_by_email(member.email)
            if existing:
                raise AppException(
                    "Email already registered",
                    status_code=409
                )

            new_member = repo.create_member(member.model_dump())

        await log_action(
            action="REGISTER",
            entity_type="MEMBER",
            entity_id=new_member.id,
            member_id=new_member.id,
            details={"email": new_member.email},
        )

        return new_member

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while registering member",
            status_code=500
        )


async def update_member_service(
    member_id: UUID,
    member_data: MemberUpdate
):
    """Update member."""
    try:
        with MemberRepository() as repo:
            db_member = repo.get_member_by_id(member_id)
            if not db_member:
                raise AppException("Member not found", status_code=404)

            updated_member = repo.update_member(
                db_member,
                member_data.model_dump(exclude_unset=True)
            )

        await create_notification(
            member_id=db_member.id,
            notification_type="UPDATE",
            title="Profile Updated",
            message=f"{updated_member.name} profile has been updated successfully",
        )

        return updated_member

    except AppException:
        raise
    except Exception:
        raise AppException(
            "Something went wrong while updating member",
            status_code=500
        )


async def deactivate_member_service(member_id: UUID) -> dict:
    """Deactivate member."""
    try:
        with MemberRepository() as repo:
            db_member = repo.get_member_by_id(member_id)
            if not db_member:
                raise AppException("Member not found", status_code=404)

            repo.deactivate_member(db_member)

        await create_notification(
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
            status_code=500
        )