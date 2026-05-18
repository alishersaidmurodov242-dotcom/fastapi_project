from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from typing import Generator

# SQLite database URL
DATABASE_URL = "sqlite:///./gym.db"

# Engine yaratish
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class - models uchun
Base = declarative_base()


# Database session dependency - FastAPI routers uchun
def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
