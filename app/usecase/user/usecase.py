from typing import TYPE_CHECKING
from app.schemas.user import UserList, UserResponse, UserToCreate, CreateRequest, LoginRequest
from app.store.accessors.user.accessor import UserAccessor
from app.store.accessors.auth.accessor import AuthAccessor
from app.utils.hash import hash

if TYPE_CHECKING:
    from app.web.app import Application


class UserUseCase:

    async def login(
            self,
            req: LoginRequest,
            user_acc: UserAccessor,
            auth_acc: AuthAccessor):
        user = await user_acc.get_user_by_login(req.login)
        if user is None:
            raise ValueError
        req_hashed, _ = hash(req.password, user.salt)
        if req_hashed != user.hashed_password:
            raise ValueError
        session_id, _ = hash(req.login + str(user.id))
        auth_acc.put(session_id, user.id)
        return session_id

    async def logout(self, session_id: str, auth_acc: AuthAccessor):
        auth_acc.remove(session_id)
        return

    async def create_user(self, req: CreateRequest, user_acc):
        hashed_password, salt = hash(req.password)
        user = UserToCreate(
            login=req.login,
            hashed_password=hashed_password,
            env=req.env,
            domain=req.domain,
            project_id=req.project_id,
            salt=salt
        )

        created_user = await user_acc.create_user(user)
        if created_user is None:
            raise ValueError
        return UserResponse.model_validate(created_user)

    async def get_users(self, user_acc):
        users = await user_acc.get_users()
        return UserList(users=[UserResponse.model_validate(user)
                        for user in users.users])

    async def lock_user(self, user_id: int, user_acc):
        locked_user = await user_acc.lock_user(user_id)
        if locked_user is None:
            return
        return UserResponse.model_validate(locked_user)

    async def release_user(self, user_id: int, user_acc):
        released_user = await user_acc.release_user(user_id)
        if released_user is None:
            return
        return UserResponse.model_validate(released_user)
