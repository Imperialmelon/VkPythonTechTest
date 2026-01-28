import json
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from fastapi import status

from app.schemas.user import CreateRequest, UserResponse
from app.dependencies.accessor import get_auth_accessor, get_user_accessor
from app.dependencies.usecase import get_user_usecase
from app.dependencies.auth import require_session

user_router = APIRouter(prefix="/users")


@user_router.get("/")
async def get_users(
        user_uc=Depends(get_user_usecase),
        user_acc=Depends(get_user_accessor),
        session_id=Depends(require_session)):
    users = await user_uc.get_users(user_acc)
    return users


@user_router.post("/", response_model=UserResponse,
                  status_code=status.HTTP_201_CREATED)
async def create_user(
        req: CreateRequest,
        user_uc=Depends(get_user_usecase),
        user_acc=Depends(get_user_accessor)):
    created_user = await user_uc.create_user(req, user_acc)
    return created_user


@user_router.put("/lock/{user_id}")
async def lock_user(
        user_id: int,
        user_uc=Depends(get_user_usecase),
        user_acc=Depends(get_user_accessor),
        session_id=Depends(require_session)):
    locked_user = await user_uc.lock_user(user_id, user_acc)
    if locked_user:
        return JSONResponse(content="user locked")
    return JSONResponse(content="user was alredy locked")


@user_router.put("/release/{user_id}")
async def release_user(
        user_id: int,
        user_uc=Depends(get_user_usecase),
        user_acc=Depends(get_user_accessor),
        session_id=Depends(require_session)):
    released_user = await user_uc.release_user(user_id, user_acc)
    if released_user:
        return JSONResponse(content="released user")
    return JSONResponse(content="user was already released")
