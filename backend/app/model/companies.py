import enum
from datetime import datetime, timezone
from pydantic import BaseModel
from sqlalchemy import JSON, Boolean, Date, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint,Column
from sqlalchemy.orm import mapped_column, relationship
from core.db import Base

def utcnow() -> datetime:
    return datetime.now(timezone.utc)

class Company (Base):
    __tablename__ = "companies"
    
    id = Column(Integer,primary_key=True,index=True, uniqe=True)
    company_name = Column(String(100),unique=True, index= True)
    logo_path = Column (String(255))
    date_of_company = Column (DateTime,defualt= "dd/mm/yyyy")
    history_of_company = Column (Text)
    website_company = Column(String(255),unique=True)
    company_founded = Column(DateTime,default=utcnow)
    address = Column(String(255))
    city = Column(String(100))
    province = Column(String(100))
    country = Column(String(100))
    postal_code = Column(String(20))
    fb_link = Column(String(255))
    tw_link = Column(String(255))
    ln_link = Column(String(255))
    telegram_link = Column(String(255))
    verification_status = Column(Boolean,default=False)
    vision = Column(Text)
    benefits = Column(Text)
    workind_days = Column(String(100))
    working_hours = Column(String(100))
    hr_contact = Column(String(100))
    hr_emial = Column(String(100))
    hr_phone = Column(String(100))
    status = Column(Boolean,default=True)
    description = Column(Text)
    craeted_at = Column(DateTime,default=utcnow)
    updated_at = Column(DateTime,default=utcnow,onupdate=utcnow)
    # user relationship with company
    user_id = Column(Integer,ForeignKey("users.id"))
    user = relationship("User", back_populates="company")
    # industry relationship with company
    industry_id = Column(Integer,ForeignKey("industries.id"))
    industry = relationship("Industry", back_populates="companies")
    
    
    

