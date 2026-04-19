"""
Database configuration and connection management.
"""

import os
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool
from contextlib import contextmanager
from typing import Generator

from .models import Base
from .config import settings


def get_database_url() -> str:
    """Construct database URL from environment variables."""
    if os.getenv("DATABASE_URL"):
        return os.getenv("DATABASE_URL")
    
    user = settings.db_user
    password = settings.db_password
    host = settings.db_host
    port = settings.db_port
    database = settings.db_name
    
    return f"postgresql://{user}:{password}@{host}:{port}/{database}"


# Create engine
engine = create_engine(
    get_database_url(),
    echo=settings.sql_echo,
    pool_pre_ping=True,  # Test connections before using
    poolclass=NullPool if settings.environment == "test" else None,
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
)


def init_db():
    """Initialize database - create all tables."""
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created/verified")


def drop_db():
    """Drop all tables (for testing/reset)."""
    Base.metadata.drop_all(bind=engine)
    print("✓ Database tables dropped")


def get_db() -> Generator[Session, None, None]:
    """
    Dependency for FastAPI to get database session.
    
    Usage in endpoint:
        async def endpoint(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_context() -> Generator[Session, None, None]:
    """
    Context manager for database access outside of API endpoints.
    
    Usage:
        with get_db_context() as db:
            data = db.query(Model).first()
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
