from fastapi import HTTPException , status , Depends , APIRouter
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, UserScore, Question
from app.schemas import UserResponse, QuestionCreate, QuestionUpdate, QuestionResponse , QuestionAdminResponse
from app.dependencies import get_current_admin

router = APIRouter(tags=["Admin"])

@router.get("/admin/users" , response_model=list[UserResponse])
def get_all_users(
    db:Session = Depends(get_db),
    admin : User = Depends(get_current_admin)
):
    users = db.query(User).order_by(User.id).all()
    return users

@router.delete("/admin/users/{user_id}" , status_code=status.HTTP_200_OK)
def delete_user(
    user_id:int,
    db :Session = Depends(get_db),
    admin : User = Depends(get_current_admin)):

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404 , detail="کاربر یافت نشد")
    if user.is_admin:
        raise HTTPException(status_code=400 , detail="امکان حذف ادمین وجود ندارد")

    #حذف نمرات کاربر
    db.query(UserScore).filter(UserScore.user_id == user_id).delete()
    #حذف خود کاربر
    db.delete(user)
    db.commit()

    return {"message": f"کاربر {user.username} با موفقیت حذف شد"}


@router.get("/admin/questions" , response_model=list[QuestionAdminResponse])
def get_all_questions(
    db : Session = Depends(get_db),
    admin : User = Depends(get_current_admin)
):
    questions = db.query(Question).all() 
    return questions

@router.post("/admin/questions" , response_model=QuestionResponse ,status_code=status.HTTP_201_CREATED)
def create_question(
    question_data: QuestionCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)):

    new_question = Question(
    sentence=question_data.sentence,
    option1=question_data.option1,
    option2=question_data.option2,
    option3=question_data.option3,
    option4=question_data.option4,
    correct_answer=question_data.correct_answer)

    db.add(new_question)
    db.commit()
    db.refresh(new_question)
    return new_question

@router.put("/admin/questions/{question_id}" , response_model= QuestionResponse)
def update_question(
    question_id : int,
    question_data : QuestionUpdate,
    db : Session = Depends(get_db),
    admin : User = Depends(get_current_admin)
):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question :
        raise HTTPException(status_code=404 , detail="سوال یافت نشد")
    
    update_data = question_data.model_dump(exclude_unset=True)
    for key , value in update_data.items():
        setattr(question , key , value)

    db.commit()
    db.refresh(question)
    return question

@router.delete("/admin/questions/{question_id}")
def delete_question(
    question_id : int,
    db : Session = Depends(get_db),
    admin : User = Depends(get_current_admin)
):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="سوال یافت نشد")
      
    db.delete(question)
    db.commit()
    return {"message" : "سوال با موفقیت حذف شد"}

