from fastapi import APIRouter, Depends, Cookie
from fastapi.responses import JSONResponse
from fastapi import status

from app.schemas.user import LoginRequest
from app.dependencies.accessor import get_auth_accessor, get_user_accessor
from app.dependencies.usecase import get_user_usecase
from app.dependencies.auth import require_session

auth_router = APIRouter(prefix="/auth")


@auth_router.post("/login")
async def login(
        req: LoginRequest,
        user_uc=Depends(get_user_usecase),
        user_acc=Depends(get_user_accessor),
        auth_acc=Depends(get_auth_accessor)):
    try:
        session_id = await user_uc.login(req, user_acc, auth_acc)
        response = JSONResponse(
            status_code=status.HTTP_200_OK,
            content="Success")
        response.set_cookie(key="session_id", value=session_id,
                            httponly=True,
                            max_age=3600,
                            path="/")
        return response
    except ValueError:
        response = JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content="failure")
        return response


@auth_router.post("/logout")
async def logout(
        user_uc=Depends(get_user_usecase),
        user_acc=Depends(get_user_accessor),
        auth_acc=Depends(get_auth_accessor),
        session_id=Depends(require_session)):
    user = await user_uc.logout(session_id, auth_acc)
    response = JSONResponse(status_code=status.HTTP_200_OK, content="Success")
    response.delete_cookie("session_id")
    return response
