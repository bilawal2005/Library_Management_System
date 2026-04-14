"""Database dependency for FastAPI."""

from sqlalchemy.orm import Session

from app.database import SessionLocal


def get_db():
    """Provide database session dependency."""
    db: Session = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
