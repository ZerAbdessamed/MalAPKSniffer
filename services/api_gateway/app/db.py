from sqlalchemy import create_engine, Column, String, Integer, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from .config import DATABASE_URL

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class Scan(Base):
    __tablename__ = "scans"
    id = Column(String, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    sha256 = Column(String, nullable=False, index=True)
    status = Column(String, default="queued")
    verdict = Column(String, nullable=True)
    risk_score = Column(Integer, nullable=True)
    result_json = Column(Text, nullable=True)
    created_at = Column(String, nullable=False)

Base.metadata.create_all(bind=engine)
