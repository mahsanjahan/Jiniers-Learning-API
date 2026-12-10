from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers import auth , quiz , ai , admin

# ساخت جدول‌های دیتابیس
Base.metadata.create_all(bind=engine)

# ساخت اپ
app = FastAPI(
    title="Jiniers Learning API",
    description="پروژه Jiniers Learning API ",
    version="1.0.0"
)

# Endpoint ریشه
@app.get("/")
def read_root():
    return {"message": "به API جینیرز لرنینگ خوش آمدید! 🎉"}

# وصل کردن Routerها
app.include_router(auth.router)
app.include_router(quiz.router)
app.include_router(ai.router)
app.include_router(admin.router)