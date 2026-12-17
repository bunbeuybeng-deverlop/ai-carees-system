from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2AuthorizationCodeBearer
from sqlalchemy.orm import Session

from core.db import get_db
from model.user import User 
from core.security import decode_token

oauth2_schema = OAuth2AuthorizationCodeBearer(tokenUrl="login",auto_error=False)

def get_current_user(
    token: str | None = Depends(oauth2_schema),
    db: Session = Depends(get_db),
)->User:
    if not token:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Authentication token required")
    username = decode_token(token)
    user = db.query(User).filter(User.username == username).first() if username else None
    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid or exprire token")
    
    return user

def get_current_user_optional(
    token: str | None = Depends(oauth2_schema),
    db: Session = Depends(get_db),
)->User | None:
    if not token:
        return None
    
    try:
        username = decode_token(token)
        return db.query(User).filter(User.username == username).first() if username else None
    except Exception:
        return None
    
def require_admin(
    user: User = Depends(get_current_user)) ->User:
    
    if user.role not in ["admin"]:
        raise HTTPException(status.HTTP_403_FORBIDDEN,"Admin access require")
    return user




    



