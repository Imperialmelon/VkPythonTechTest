import typing
from dataclasses import dataclass

import yaml

if typing.TYPE_CHECKING:
    from app.web.app import Application


@dataclass
class PostgresConfig:
    host: str = "localhost"
    port: int = 5429
    user: str = "postgres"
    password: str = "postgres"
    database: str = "postgres"


@dataclass
class RedisConfig:
    host: str = "localhost"
    port: int = 6379
    password: str = "redis"
    database: str = "redis"


@dataclass
class Config:
    postgres: PostgresConfig | None = None
    redis: RedisConfig | None = None


def setup_config(app: "Application", config_path: str):
    with open(config_path, "r") as f:
        raw_config = yaml.safe_load(f)

    app.config = Config(
        postgres=PostgresConfig(**raw_config["postgres"]),
        redis=RedisConfig(**raw_config["redis"]),
    )
