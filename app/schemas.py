from pydantic import BaseModel , model_validator , Field
from datetime import datetime

#اسکیما ثبت نام کاربر
class UserCreate(BaseModel):
    username : str
    password : str

#اسکیما ورود کاربر
class UserLogin(BaseModel):
    username : str
    password : str

#اسیکما خروجی نمایش کاربر
class UserResponse(BaseModel):
    id : int
    username : str
    is_admin : bool
    created_date : datetime

    class Config:
        from_attributes = True   

#اسکیما نمایش سوال 
class QuestionResponse(BaseModel):
    id : int
    sentence : str
    option1 : str
    option2 : str
    option3 : str
    option4 : str

    class Config:
        from_attributes = True

#اسکیما ثبت نمره
class ScoreCreate(BaseModel):
    score : int
    total_questions : int
    @model_validator(mode='after')
    def check_score_logic(self):
        if self.total_questions <= 0 :
            raise ValueError("تعداد کل سوالات باید بیشتر از 0 باشد")

        if self.score < 0 :
            raise ValueError("نمره نمیتواند منفی باشد")

        if self.total_questions < self.score:
            raise ValueError("تعداد کل سوالات نمیتواند کمتر از نمره باشد")

        return self

#اسکیما نمایش نمره
class ScoreResponse(BaseModel):
    id : int
    score : int
    total_questions : int
    date : datetime

    class Config:
        from_attributes = True

class UserWithTokenResponse(BaseModel):
    user: UserResponse
    access_token: str
    token_type: str = "bearer"

#اسکیما ورودی هوش مصنوعی
class GrammarCheckRequest(BaseModel):
    sentence: str

#اسکیما خروجی هوش مصنوعی
class GrammarCheckResponse(BaseModel):
    tense: str
    is_correct: bool
    explanation: str

#اسکیما ساخت سوال 
class QuestionCreate(BaseModel):
    sentence : str
    option1 : str
    option2 : str
    option3 : str
    option4 : str
    correct_answer: int = Field(ge=1, le=4, description="شماره پاسخ صحیح باید بین 1 تا 4 باشد")

#اسکیما ویرایش سوال 
class QuestionUpdate(BaseModel):
    sentence: str | None = None
    option1: str | None = None
    option2: str | None = None
    option3: str | None = None
    option4: str | None = None
    correct_answer: int | None = Field(default=None, ge=1, le=4, description="شماره پاسخ صحیح باید بین 1 تا 4 باشد")

#اسکیما نمایش سوال و پاسخ به ادمین
class QuestionAdminResponse(BaseModel):
    id: int
    sentence: str
    option1: str
    option2: str
    option3: str
    option4: str
    correct_answer: int

    class Config:
        from_attributes = True