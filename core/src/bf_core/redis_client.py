from functools import lru_cache

import redis

from bf_core.config import get_redis_settings


@lru_cache
def get_redis() -> redis.Redis:
    return redis.from_url(str(get_redis_settings().url))
