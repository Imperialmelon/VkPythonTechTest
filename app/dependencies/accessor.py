import typing


if typing.TYPE_CHECKING:
    from app.web.app import Application


def get_user_accessor():
    from app.web.app import app
    return app.user


def get_auth_accessor():
    from app.web.app import app
    return app.auth
