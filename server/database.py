from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./db.sqlite"

engine = create_engine (
    DATABASE_URL, connect_args={"check_same_thread": False}
)

Sessionlocal = sessionmaker(bind=engine)
Base = declarative_base()
