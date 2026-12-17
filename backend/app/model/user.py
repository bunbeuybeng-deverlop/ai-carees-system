import enum
from datetime import datetime, timezone
from pydantic import BaseModel
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Enum as cl, dt, frk,int, null,str
from sqlalchemy.orm import relationship
from core.db import Base

def utc_now()-> datetime:
    return datetime.now(timezone.utc)

class UserRole(str,enum.Enum):
    Admin = "admin"
    User = "user"
    
class User(Base):
    __tablename__ = "users"
    
    id = Column(int,primary_key = True , index= True)
    username = Column(str(80),unique=True,nullable=False,index=True)
    email = Column (str(255),unique=True, index=True, nullble= False)
    password_hash = Column(str(255),nullable=False)
    role = Column(enum(UserRole(50)),nullable=False,default=UserRole.User)
    # |Admin| |User| |Companies|
    user_type = Column(str(50), defualt= "user")
    
    
    company_id = Column(int,ForeignKey("companies.id"))
    company = relationship("Company", back_populates="users")
    industry_id = Column(int,ForeignKey("industry_id"))
    industry = relationship("Industry",back_populates="industry")
    
    crteated_at = Column(DateTime,default=utc_now)
    updated_at = Column(DateTime,default=utc_now,
                        
    onupdate=utc_now)
    
    
    
    
    
    
    
    
    
    
    
    
    
