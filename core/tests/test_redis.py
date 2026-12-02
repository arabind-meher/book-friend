from bf_core.redis_client import get_redis


def test_redis_client():
    redis_client = get_redis()

    assert redis_client.ping()
