from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

#آدرس فایل دیتابیسم
SQLALCHEMY_DATABASE_URL =  "sqlite:///./jiniers_learning.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL , connect_args= {"check_same_thread":False})

SessionLocal = sessionmaker(autocommit = False , autoflush= False , bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
