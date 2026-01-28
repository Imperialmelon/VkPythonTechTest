from contextlib import asynccontextmanager

from fastapi import FastAPI
from pathlib import Path


from app.routers.auth.router import auth_router
from app.routers.user.router import user_router

config_path = Path(__file__).parent / "config.yml"


@asynccontextmanager
async def lifespan(fastapi_app: FastAPI):
    from app.web.app import setup_app

    app_instance = setup_app(config_path)

    await app_instance.on_startup()

    yield

    await app_instance.on_cleanup()

app = FastAPI(lifespan=lifespan)

app.include_router(auth_router)
app.include_router(user_router)
