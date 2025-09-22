
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from src.fair_guidance.commons import app_settings as settings

DATABASE_URL = settings.get("DATABASE_URL") or settings.database_url
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
