import typing
from app.store.database.postrges import Postrges
from app.store.database.redis import Redis
from app.store.accessors.user.accessor import UserAccessor
from app.store.accessors.auth.accessor import AuthAccessor

if typing.TYPE_CHECKING:
    from app.web.app import Application


class Store:
    def __init__(self, app: "Application"):
        self.user_accessor = UserAccessor(app)
        self.auth_accessor = AuthAccessor(app)


def setup_store(app: "Application"):
    app.postgres = Postrges(app)
    app.app_on_startup.append(app.postgres.connect)
    app.app_on_cleanup.append(app.postgres.disconnect)
    app.redis = Redis(app)
    app.app_on_startup.append(app.redis.connect)
    app.app_on_cleanup.append(app.redis.disconnect)
    app.store = Store(app)
