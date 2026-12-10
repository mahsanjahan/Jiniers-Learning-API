from passlib.context import CryptContext
from datetime import timedelta,datetime,timezone
from jose import jwt , JWTError
import os
from dotenv import load_dotenv

psw_context = CryptContext(schemes=["bcrypt"] , deprecated = "auto")
#پسورد خام رو میگیره و هش میکنه 
def hash_password(password : str) -> str:
    return psw_context.hash(password)

#پسورد خام رو با هش شده مقایسه میکنه
def verify_password(plain_text : str , hashed_password : str) -> bool:
    return psw_context.verify(plain_text,hashed_password)

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

def create_access_token(user_id: int, is_admin: bool) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "user_id": user_id,
        "is_admin": is_admin,
        "exp": expire
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None