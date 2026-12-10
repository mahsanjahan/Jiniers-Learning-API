from sqlalchemy import Column, Integer, String, Boolean, DateTime , ForeignKey
from sqlalchemy.orm import declarative_base
from datetime import datetime


Base = declarative_base()

#جدول کاربران
class User(Base):
    __tablename__="users"

    id = Column(Integer , primary_key=True , index=True)
    username = Column(String ,unique=True,index=True )
    password = Column(String)
    is_admin = Column(Boolean , default=False)
    created_date = Column(DateTime , default=datetime.utcnow)

#جدول سوال ها
class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer , primary_key=True , index=True)
    sentence = Column(String)
    option1 = Column(String)
    option2 = Column(String)
    option3 = Column(String)
    option4 = Column(String)
    correct_answer = Column(Integer)

class UserScore(Base):
    __tablename__ = "user_scores"
    id = Column(Integer , primary_key=True , index=True)    
    user_id = Column(Integer , ForeignKey("users.id"))
    score = Column(Integer)
    total_questions = Column(Integer)
    date = Column(DateTime , default=datetime.utcnow)

class UserStat(Base):
    __tablename__ = "user_stats"
    id = Column(Integer , primary_key=True , index=True)
    question_id = Column(Integer , ForeignKey("questions.id"))
    wrong_count = Column(Integer , default=0)
    right_count = Column(Integer , default=0)