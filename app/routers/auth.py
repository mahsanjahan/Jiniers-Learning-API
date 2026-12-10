from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserResponse, UserWithTokenResponse , UserLogin
from app.security import hash_password, create_access_token , verify_password

router = APIRouter(tags=["Authentication"])

@router.post("/register", response_model=UserWithTokenResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == user_data.username).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="این نام کاربری قبلاً ثبت شده است"
        )
    
    hashed_pw = hash_password(user_data.password)
    
    new_user = User(
        username=user_data.username,
        password=hashed_pw,
        is_admin=False
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    token = create_access_token(new_user.id, new_user.is_admin)
    
    return UserWithTokenResponse(
        user=UserResponse(
            id=new_user.id,
            username=new_user.username,
            is_admin=new_user.is_admin,
            created_date=new_user.created_date
        ),
        access_token=token
    )


@router.post("/login" , response_model=UserWithTokenResponse)
def login(user_data : UserLogin , db : Session = Depends(get_db)):
    user = db.query(User).filter(User.username == user_data.username).first()
    #بررسی وجود کاربر
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="نام کاربری یا رمز عبور اشتباه است"
        )

    #بررسی رمز عبور
    if not verify_password(user_data.password , user.password):
        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="نام کاربری یا رمز عبور اشتباه است"
            )

    token = create_access_token(user.id , user.is_admin)

    return UserWithTokenResponse(
    user=UserResponse(
        id=user.id,
        username=user.username,
        is_admin=user.is_admin,
        created_date=user.created_date
    ),
    access_token=token
)