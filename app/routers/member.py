from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date
from typing import List
from app.database import get_db
from app.models import User, Member
from app.schemas import MemberCreate, MemberUpdate, MemberResponse, MemberDetailResponse
from app.auth import get_current_user

router = APIRouter(prefix="/members", tags=["Members"])


# ===== CREATE - Member qo'shish =====

@router.post("/", response_model=MemberResponse)
def create_member(
    member_data: MemberCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Yangi member qo'shadi.
    Protected route - JWT token kerak.
    """
    new_member = Member(
        full_name=member_data.full_name,
        phone=member_data.phone,
        membership_type=member_data.membership_type,
        start_date=member_data.start_date,
        end_date=member_data.end_date,
        is_active=True,
        user_id=current_user.id
    )
    
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    
    return new_member


# ===== READ - Barcha memberlar =====

@router.get("/", response_model=List[MemberResponse])
def get_all_members(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    skip: int = 0,
    limit: int = 100
):
    """
    Barcha memberlarni oladi.
    Protected route - JWT token kerak.
    skip va limit bilan pagination.
    """
    members = db.query(Member).filter(
        Member.user_id == current_user.id
    ).offset(skip).limit(limit).all()
    
    return members


# ===== READ - Bitta member =====

@router.get("/{member_id}", response_model=MemberDetailResponse)
def get_member(
    member_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Bitta memberni oladi (ID bilan).
    Protected route - JWT token kerak.
    """
    member = db.query(Member).filter(
        Member.id == member_id,
        Member.user_id == current_user.id
    ).first()
    
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Member not found"
        )
    
    return member


# ===== UPDATE - Member o'zgartirish =====

@router.put("/{member_id}", response_model=MemberResponse)
def update_member(
    member_id: int,
    member_data: MemberUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Member ma'lumotlarini yangilaydi.
    Protected route - JWT token kerak.
    """
    member = db.query(Member).filter(
        Member.id == member_id,
        Member.user_id == current_user.id
    ).first()
    
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Member not found"
        )
    
    # Yangilanadigan fieldlar
    if member_data.full_name is not None:
        member.full_name = member_data.full_name
    if member_data.phone is not None:
        member.phone = member_data.phone
    if member_data.membership_type is not None:
        member.membership_type = member_data.membership_type
    if member_data.start_date is not None:
        member.start_date = member_data.start_date
    if member_data.end_date is not None:
        member.end_date = member_data.end_date
    if member_data.is_active is not None:
        member.is_active = member_data.is_active
    
    db.commit()
    db.refresh(member)
    
    return member


# ===== DELETE - Member o'chirish =====

@router.delete("/{member_id}")
def delete_member(
    member_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Memberni o'chiradi.
    Protected route - JWT token kerak.
    """
    member = db.query(Member).filter(
        Member.id == member_id,
        Member.user_id == current_user.id
    ).first()
    
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Member not found"
        )
    
    db.delete(member)
    db.commit()
    
    return {"message": "Member deleted successfully"}


# ===== FILTER - Active memberlar =====

@router.get("/filter/active", response_model=List[MemberResponse])
def get_active_members(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Faqat aktiv memberlarni oladi.
    Protected route - JWT token kerak.
    """
    active_members = db.query(Member).filter(
        Member.user_id == current_user.id,
        Member.is_active == True
    ).all()
    
    return active_members


# ===== FILTER - Expired memberlar =====

@router.get("/filter/expired", response_model=List[MemberResponse])
def get_expired_members(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Faqat expired memberlarni oladi (end_date < bugun).
    Protected route - JWT token kerak.
    """
    today = date.today()
    expired_members = db.query(Member).filter(
        Member.user_id == current_user.id,
        Member.end_date < today
    ).all()
    
    return expired_members


# ===== FILTER - Membership type bilan =====

@router.get("/filter/type/{membership_type}", response_model=List[MemberResponse])
def get_members_by_type(
    membership_type: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Membership type bilan memberlarni oladi (Basic, Premium, VIP).
    Protected route - JWT token kerak.
    """
    members = db.query(Member).filter(
        Member.user_id == current_user.id,
        Member.membership_type == membership_type
    ).all()
    
    return members
