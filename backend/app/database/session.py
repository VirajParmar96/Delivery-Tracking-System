from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import create_engine
from typing import Generator
from app.core.config import get_app_config

Base = declarative_base()                       # define database as class

config = get_app_config()                       # for database url
engine = create_engine(config.db_url)           # connectivity to the database

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db() -> Generator[Session, None, None]:
    """generates the session and yield the db instance

    Yields:
        Generator[Session, None, None]: Session object instance
    """
    db = SessionLocal()             # open new db session
    try:
        yield db
    finally:
        db.close()