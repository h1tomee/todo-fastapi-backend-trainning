from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column
from uuid import uuid4
from app.core.config import settings


engine = create_engine(settings.DATABASE_URL)

Sessionlocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))
    
def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()