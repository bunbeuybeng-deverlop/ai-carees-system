from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from core.db import Base

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone_number = Column(String(20))
    address = Column(String(255))
    city = Column(String(100))
    province = Column(String(100))
    country = Column(String(100))
    postal_code = Column(String(20))
    date_of_birth = Column(DateTime)
    gender = Column(String(10))
    education_level = Column(String(50))
    major = Column(String(100))
    gpa = Column(String(10))
    skills = Column(Text)
    experience = Column(Text)
    resume_path = Column(String(255))
    linkedin_profile = Column(String(255))
    github_profile = Column(String(255))
    portfolio_link = Column(String(255))
    
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="student")