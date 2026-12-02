from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from bf_core.config import PostgresSettings, get_postgres_settings


def make_engine(settings: PostgresSettings) -> Engine:
    return create_engine(settings.url, pool_pre_ping=True)


@lru_cache
def get_engine() -> Engine:
    return make_engine(get_postgres_settings())


@lru_cache
def get_sessionmaker() -> sessionmaker[Session]:
    return sessionmaker(bind=get_engine())
