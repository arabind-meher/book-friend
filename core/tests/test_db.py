from sqlalchemy import text

from bf_core.db import get_sessionmaker


def test_sessionmaker_can_query_postgres():
    session_factory = get_sessionmaker()
    with session_factory() as session:
        result = session.execute(text("SELECT 1;"))
        assert result.scalar_one() == 1
