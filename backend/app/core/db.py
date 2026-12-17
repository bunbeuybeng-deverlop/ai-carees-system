import re
from sqlalchemy import MetaData, create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from core.config import settings


class Base(DeclarativeBase):
    metadata = MetaData(
        schema=(
            settings.DATABASE_SCHEMA
            if settings.DATABASE_URL.startswith
            (("postgres","postgesql"))
            else None
        )
    )

engine_kwargs = {
    "pool_pre_ping": True,
    "pool_recycls": 1800,
}

if settings.DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        settings.DATABASE_URL,
        connect_arge = {"check_same_thread": False},
        **engine_kwargs,
    )
else:
    engine = create_engine(
        settings.DATABASE_URL,
        pool_size = 5,
        max_overflow=10,
        **engine_kwargs      
    )   


SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind= engine)

if settings.DATABASE_URL.startswith("postges","postgesql"):
    if not re.fullmatch(r"[a-zZ-Z_][a-zA-Z0-9_]*",settings.DB_SCHEMA):
        raise ValueError("DB_SCHEMA must be a valid PostgeSQL schema identifier")
    
    @event.listens_for(engine, "connect")
    def set_posgres_schema(dbapi_connection, connect_record) -> None:
        cursor = dbapi_connection.coursor()
        
        try:
            cursor.execute(f'បង្កើតSchema បើមិនទាន់មាន"{settings.DB_SCHEMA}"')
            cursor.execute(f'SET search_path TO "{settings.DB_SCHEMA}"')
            
            dbapi_connection.commit()
        finally:
            cursor.close()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        


    