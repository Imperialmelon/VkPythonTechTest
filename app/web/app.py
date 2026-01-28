
from inspect import isawaitable
from app.store import Store, setup_store
from app.store.database.postrges import Postrges
from app.store.database.redis import Redis
from app.web.config import Config, setup_config
from app.usecase.user.usecase import UserUseCase
from app.usecase import setup_usecase


class Application:
    config: Config | None = None
    store: Store | None = None
    postgres: Postrges | None = None
    redis: Redis | None = None
    user_usecase: UserUseCase | None = None
    app_on_startup: list
    app_on_cleanup: list

    def __init__(self):
        self.app_on_startup: list = []
        self.app_on_cleanup: list = []

    async def on_startup(self):
        for f in self.app_on_startup:
            await f(self)

    async def on_cleanup(self):
        for f in self.app_on_cleanup:
            await f(self)

    @property
    def user(self):
        return self.store.user_accessor

    @property
    def auth(self):
        return self.store.auth_accessor


app = Application()


def setup_app(config_path: str) -> Application:
    setup_config(app, config_path)
    setup_store(app)
    setup_usecase(app)
    return app
