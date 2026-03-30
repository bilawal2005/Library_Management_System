
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.dependencies.database import get_db
from app.models.member import Member
from app.models.borrow_record import BorrowRecord
from app.schemas.member import MemberCreate, MemberUpdate, MemberResponse

router = APIRouter(prefix="/members", tags=["Members"])


@router.get("/", response_model=List[MemberResponse])
def list_members(skip: int = 0,limit: int = 10,db: Session = Depends(get_db)):
    members = db.query(Member).offset(skip).limit(limit).all()
    return members


@router.get("/{id}", response_model=MemberResponse)
def get_member(id: int, db: Session = Depends(get_db)):
    member = db.query(Member).filter(Member.id == id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    borrow_history = db.query(BorrowRecord).filter(BorrowRecord.member_id == id).all()
    member.borrow_history = borrow_history
    return member


@router.post("/", response_model=MemberResponse)
def register_member(member: MemberCreate, db: Session = Depends(get_db)):
    existing_member = db.query(Member).filter(Member.email == member.email).first()
    if existing_member:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_member = Member(**member.model_dump())
    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member


@router.put("/{id}", response_model=MemberResponse)
def update_member(id: int, member: MemberUpdate, db: Session = Depends(get_db)):
    db_member = db.query(Member).filter(Member.id == id).first()
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")

    for key, value in member.model_dump(exclude_unset=True).items():
        setattr(db_member, key, value)
    db.commit()
    db.refresh(db_member)

    return db_member


@router.delete("/{id}")
def deactivate_member(id: int, db: Session = Depends(get_db)):
    db_member = db.query(Member).filter(Member.id == id).first()
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")

    db_member.is_active = False
    db.commit()
    db.refresh(db_member)

    return {"detail": "Member deactivated successfully"}