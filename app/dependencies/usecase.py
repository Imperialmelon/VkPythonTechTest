import typing


if typing.TYPE_CHECKING:
    from app.web.app import Application


def get_user_usecase():
    from app.web.app import app
    return app.user_usecase
