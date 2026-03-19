from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Base class for all database models."""
    pass


def get_db() -> Generator[Session, None, None]:
    """Provides a database session for each request"""
    db = SessionLocal()
    try:
        logger.debug("Database session opened")
        yield db
    except Exception:
        logger.exception("Error during database session, rolling back")
        db.rollback()
        raise
    finally:
        db.close()
        logger.debug("Database session closed")


def init_db() -> None:
    """Creates all database tables."""
    logger.info("Initialising database")
    Base.metadata.create_all(bind=engine)
    logger.info("Database ready")