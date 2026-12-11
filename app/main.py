from fastapi import FastAPI

from app.controller.student_controller import router as student_router
from app.controller.teacher_controller import router as teacher_router
from app.controller.group_controller import router as group_router
from app.controller.subscription_controller import router as subscription_router
from app.controller.lesson_controller import router as lesson_router


app = FastAPI(
    title="English School Management System",
    description="REST API для управления школой английского языка",
    version="1.0.0"
)


app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(group_router)
app.include_router(subscription_router)
app.include_router(lesson_router)


@app.get("/")
def home():
    return {
        "message": "English School Management System is running"
    }