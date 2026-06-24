from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from settings import settings

# Use DATABASE_URL from .env if provided, otherwise fall back to a local SQLite file.
# SQLite requires no installation or account — the file is created automatically.
DATABASE_URL = settings.database_url

# connect_args is only needed for SQLite (handles multi-threaded FastAPI requests)
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()