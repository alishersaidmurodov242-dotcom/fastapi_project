from pydantic import BaseModel
from datetime import date
from typing import Optional, List


# ===== USER SCHEMAS =====

class UserRegister(BaseModel):
    username: str
    email: str
    password: str

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True


# ===== TOKEN SCHEMA =====

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


# ===== MEMBER SCHEMAS =====

class MemberCreate(BaseModel):
    full_name: str
    phone: str
    membership_type: str  # Basic, Premium, VIP
    start_date: date
    end_date: date

    class Config:
        from_attributes = True


class MemberUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    membership_type: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    is_active: Optional[bool] = None

    class Config:
        from_attributes = True


class MemberResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    membership_type: str
    start_date: date
    end_date: date
    is_active: bool
    user_id: int

    class Config:
        from_attributes = True


class MemberDetailResponse(MemberResponse):
    user: UserResponse
