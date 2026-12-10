from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import Question, UserScore, User
from app.schemas import QuestionResponse, ScoreCreate, ScoreResponse
from app.dependencies import get_current_user

router = APIRouter(tags=["Quiz"])

@router.get("/questions",response_model=list[QuestionResponse])
def get_questions(db : Session= Depends(get_db)):
    questions = db.query(Question).order_by(func.random()).all()
    if not questions:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="هیچ سوالی در دیتابیس وجود ندارد"
        )
    return questions

@router.post("/scores", response_model=ScoreResponse , status_code=status.HTTP_201_CREATED)
def save_score(
    score_data : ScoreCreate ,
    db : Session = Depends(get_db),
    current_user : User = Depends(get_current_user)):

    new_score = UserScore(
        user_id = current_user.id,
        score = score_data.score,
        total_questions = score_data.total_questions
    )

    db.add(new_score)
    db.commit()
    db.refresh(new_score)

    return new_score

@router.get("/my_scores" , response_model=list[ScoreResponse])
def get_my_scores(
    db : Session = Depends(get_db),
    current_user : User = Depends(get_current_user)) :

    scores = db.query(UserScore).filter(
        UserScore.user_id == current_user.id 
        ).order_by(UserScore.date.asc()).all()

    return scores