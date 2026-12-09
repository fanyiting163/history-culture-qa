from fastapi import APIRouter, Depends

from app.api import admin, auth, chat, documents, feedback, health, kg
from app.api.deps import get_current_user
from app.models import User
from app.schemas.auth import UserOut

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(documents.router)
api_router.include_router(chat.router)
api_router.include_router(kg.router)
api_router.include_router(feedback.router)
api_router.include_router(admin.router)


@api_router.get("/me", response_model=UserOut, tags=["auth"])
def me(user: User = Depends(get_current_user)) -> User:
    return user
