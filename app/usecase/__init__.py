from typing import TYPE_CHECKING
from app.usecase.user.usecase import UserUseCase


if TYPE_CHECKING:
    from app.web.app import Application


def setup_usecase(app: "Application"):
    app.user_usecase = UserUseCase()
