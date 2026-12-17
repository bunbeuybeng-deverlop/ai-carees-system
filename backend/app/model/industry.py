from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from core.db import Base

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

class Industry(Base):
    __tablename__ = "industries"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, index=True)
    description = Column(String(255))
    created_at = Column(DateTime, default=utc_now)
    updated_at = Column(DateTime, default=utc_now, onupdate=utc_now)
    
    
    #company relationships with industry
    companies_id = Column(Integer, ForeignKey("companies.id"))
    companies = relationship("Company", back_populates="industry")
    # category relationships with industry
    categories_id = Column(Integer, ForeignKey("categories.id"))
    categories = relationship("Category", back_populates="industry")