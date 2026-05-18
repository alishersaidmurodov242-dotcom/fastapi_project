from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import date
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    password = Column(String(255))  # Hashed password saqlanadi

    # Member bilan relationship
    members = relationship("Member", back_populates="user")


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), index=True)
    phone = Column(String(20))
    membership_type = Column(String(50))  # Basic, Premium, VIP
    start_date = Column(Date, default=date.today)
    end_date = Column(Date)
    is_active = Column(Boolean, default=True)
    
    # User bilan relationship (foreign key)
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="members")
