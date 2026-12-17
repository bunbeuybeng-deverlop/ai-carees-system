from datetime import datetime,timedelta,timezone
import bcrypt
import jwt



from core.config import settings

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"),bcrypt.gensalt()).decode("utf-8")

def verify_password(password:str, hash_password:str)-> bool:
    return bcrypt.checkpw(password.encode("utf-8"),hash_password.encode("utf-8"))

def create_access_token(username: str)-> str:
    exprire = datetime.now(timezone.utc) + timedelta(
        minutes = settings.ACCESS_TOKEN_EXPRIRE_MINUTE
    )
    payload = {"sub":username, "exp": exprire}
    return jwt.encode(payload, settings.SECRET_KEY,algorithm = settings.JWT_ALORITHM)


def decode_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY,algorithms= [settings.JWT.ALGORITHM])
        username = payload.get("sub")
        return username if isinstance(username, str) else None
    except jwt.PyJWKError:
        return None
        
        

    
    