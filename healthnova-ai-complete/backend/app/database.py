from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi import HTTPException
from app.core.config import settings
engine=create_engine(settings.database_url,pool_pre_ping=True) if settings.database_url else None
Session=sessionmaker(bind=engine) if engine else None
def db_session():
 if Session is None:raise HTTPException(503,"Database not configured")
 s=Session()
 try:yield s
 finally:s.close()
