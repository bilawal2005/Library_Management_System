
from fastapi import APIRouter, Depends,  Query
from sqlalchemy.orm import Session
from typing import List

from app.dependencies.database import get_db
from app.services.member_service import (list_members_service,get_member_service,
                                         register_member_service,update_member_service,
                                         deactivate_member_service)
from app.schemas.member import MemberCreate, MemberUpdate, MemberResponse
from app.constant import DEFAULT_LIMIT,DEFAULT_SKIP,MAX_LIMIT

router = APIRouter(prefix="/members", tags=["Members"])


@router.get("/", response_model=List[MemberResponse])
def list_members(
    skip: int=Query(DEFAULT_SKIP,ge=1,le=5),
    limit: int = Query(DEFAULT_LIMIT,ge=1,le=MAX_LIMIT),
    db: Session = Depends(get_db)):
    
    return list_members_service(db,skip,limit)


@router.get("/{id}", response_model=MemberResponse)
def get_member(id: int, db: Session = Depends(get_db)):
    return get_member_service(db,id)


@router.post("/", response_model=MemberResponse)
async def register_member(member: MemberCreate, db: Session = Depends(get_db)):
    return await register_member_service(db,member)


@router.put("/{id}", response_model=MemberResponse)
async def update_member(id: int, member: MemberUpdate, db: Session = Depends(get_db)):
    return await update_member_service(db,id,member)


@router.patch("/{id}/deactivate")
async def deactivate_member(id: int, db: Session = Depends(get_db)):
    return await deactivate_member_service(db,id)