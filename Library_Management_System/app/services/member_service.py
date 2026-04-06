from typing import List

from sqlalchemy.orm import Session

from app.exception import AppException
from app.models.borrow_record import BorrowRecord
from app.models.member import Member
from app.repositories.member_repo import (
    create_member,
    deactivate_member,
    get_member_borrow_history,
    get_member_by_email,
    get_member_by_id,
    get_members,
    update_member,
)
from app.schemas.member import MemberCreate, MemberUpdate
from app.services.notification_service import create_notification
from app.utils.logger import log_action


def list_members_service(db: Session, skip: int = 0, limit: int = 10) -> List[Member]:
    try:
        return get_members(db, skip, limit)
    except Exception:
        raise AppException("Something went wrong while fetching members", 500)


def get_member_service(db: Session, member_id: int) -> Member:
    try:
        member = get_member_by_id(db, member_id)
        if not member:
            raise AppException("Member not found", status_code=404)

        borrow_history = get_member_borrow_history(db, member_id)
        member.borrow_history = borrow_history

        return member

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while fetching member", 500)


async def register_member_service(db: Session, member: MemberCreate) -> Member:
    try:
        existing_member = get_member_by_email(db, member.email)
        if existing_member:
            raise AppException("Email already registered", status_code=409)

        new_member = create_member(db, member.model_dump())

        try:
            await log_action(
                action="REGISTER",
                entity_type="MEMBER",
                entity_id=new_member.id,
                details={"email": new_member.email},
            )
        except Exception as e:
            raise AppException(f"Logging failed: {str(e)}", 500)

        return new_member

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while registering member", 500)


async def update_member_service(
    db: Session, member_id: int, member_data: MemberUpdate
) -> Member:
    try:
        db_member = get_member_by_id(db, member_id)
        if not db_member:
            raise AppException("Member not found", status_code=404)

        updated_member = update_member(
            db, db_member, member_data.model_dump(exclude_unset=True)
        )

        try:
            await create_notification(
                member_id=db_member.id,
                notification_type="UPDATE",
                title="Profile Updated",
                message=f"{updated_member.name} profile has been updated successfully",
            )
        except Exception as e:
            raise AppException(f"Notification failed: {str(e)}", 500)

        return updated_member

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while updating member", 500)


async def deactivate_member_service(db: Session, member_id: int) -> dict:
    try:
        db_member = get_member_by_id(db, member_id)
        if not db_member:
            raise AppException("Member not found", status_code=404)

        deactivate_member(db, db_member)

        try:
            await create_notification(
                member_id=db_member.id,
                notification_type="DEACTIVATE",
                title="Account Deactivated",
                message=f"{db_member.name} account has been deactivated",
            )
        except Exception as e:
            raise AppException(f"Notification failed: {str(e)}", 500)

        return {"detail": "Member deactivated successfully"}

    except AppException:
        raise
    except Exception:
        raise AppException("Something went wrong while deactivating member", 500)
