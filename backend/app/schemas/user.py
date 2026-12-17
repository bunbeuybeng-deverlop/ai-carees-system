from typing import Literal
from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    username :str = Field(min_length=3, max_length=25)
    password :str = Field(min_length=6)
    email: str = Field(pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[z-zA-Z]{2,}")
    role: Literal["admin","user"] = "user"
    company_id : int | None = None
    industry_id : int | None = None
    user_type : str | None = None
    
class UserOut(BaseModel):
    id : int 
    username : str 
    email : str 
    role :str
    company_id : int
    company_name :str
    industry_id : int
    user_type : str
    
    model_config = {"from attributes": True}
        
        
    