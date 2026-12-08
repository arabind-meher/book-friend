from functools import lru_cache
from pathlib import Path
from typing import ClassVar, Literal

from pydantic import Field, HttpUrl, RedisDsn, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class _Base(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


class PostgresSettings(_Base):
    model_config = SettingsConfigDict(env_prefix="POSTGRES_")

    user: str
    password: SecretStr
    db: str
    host: str = "localhost"
    port: int = 5432

    driver: ClassVar[str] = "postgresql+psycopg"

    @property
    def url(self) -> URL:
        return URL.create(
            drivername=self.driver,
            username=self.user,
            password=self.password.get_secret_value(),
            host=self.host,
            port=self.port,
            database=self.db,
        )


class RedisSettings(_Base):
    model_config = SettingsConfigDict(env_prefix="REDIS_")

    url: RedisDsn = RedisDsn("redis://localhost:6379/0")


class HardcoverSettings(_Base):
    model_config = SettingsConfigDict(env_prefix="HARDCOVER_API_")

    url: HttpUrl = HttpUrl("https://api.hardcover.app/v1/graphql")
    token: SecretStr


class PipelineSettings(_Base):
    model_config = SettingsConfigDict(env_prefix="PIPELINE_")

    data_dir: Path = Field(default=Path("./data"), validate_default=True)

    @field_validator("data_dir")
    @classmethod
    def resolve_data_dir(cls, v: Path) -> Path:
        return v.resolve()


class LoggingSettings(_Base):
    model_config = SettingsConfigDict(env_prefix="LOG_")

    level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    json_format: bool = False


@lru_cache
def get_postgres_settings() -> PostgresSettings:
    return PostgresSettings()


@lru_cache
def get_redis_settings() -> RedisSettings:
    return RedisSettings()


@lru_cache
def get_hardcover_settings() -> HardcoverSettings:
    return HardcoverSettings()


@lru_cache
def get_pipeline_settings() -> PipelineSettings:
    return PipelineSettings()


@lru_cache
def get_logging_settings() -> LoggingSettings:
    return LoggingSettings()
