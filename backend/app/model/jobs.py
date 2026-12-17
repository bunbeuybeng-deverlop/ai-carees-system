from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey,Text,DECIMAL,Boolean
from sqlalchemy.orm import relationship
from core.db import Base

def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    # job details
    description = Column(Text, nullable=False)
    requirements = Column(Text)
    responsibilities = Column(Text)
    job_type = Column(String(50))
    location = Column(String(100))
    experience_level = Column(String(50))
    education_level = Column(String(50))
    salary_range = Column(String(100))
    salary_min = Column(  DECIMAL(10, 2))
    salary_max = Column(DECIMAL(10, 2))
    currency = Column(String(10))
    application_deadline = Column(DateTime)
    is_remote = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=utc_now)
    updated_at = Column(DateTime, default=utc_now, onupdate=utc_now)
    
    company_id = Column(Integer, ForeignKey("companies.id"))
    company = relationship("Company", back_populates="jobs")
    
    category_id = Column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="jobs")