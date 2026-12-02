from sqlalchemy.engine import make_url

from bf_core.config import PipelineSettings, PostgresSettings


def make_pg(**overrides):
    values = {
        "user": "user",
        "password": "password",
        "db": "bookfriend",
    }

    values.update(overrides)
    return PostgresSettings(_env_file=None, **values)


def test_url_has_all_parts(monkeypatch):
    monkeypatch.delenv("POSTGRES_HOST", raising=False)
    monkeypatch.delenv("POSTGRES_PORT", raising=False)

    settings = make_pg()
    url = settings.url

    assert url.drivername == "postgresql+psycopg"
    assert url.username == "user"
    assert url.password == "password"
    assert url.database == "bookfriend"
    assert url.host == "localhost"
    assert url.port == 5432


def test_special_char_password_survives_round_trip():
    settings = make_pg(password="p@ss:w/rd")
    text = settings.url.render_as_string(hide_password=False)
    parsed = make_url(text)

    assert parsed == settings.url


def test_password_not_in_repr():
    settings = make_pg(password="topsecret")

    assert "topsecret" not in repr(settings)


def test_data_dir_default_is_absolute():
    settings = PipelineSettings(_env_file=None)

    assert settings.data_dir.is_absolute()


def test_data_dir_from_env_is_absolute(monkeypatch):
    monkeypatch.setenv("PIPELINE_DATA_DIR", "./somewhere")
    settings = PipelineSettings(_env_file=None)

    assert settings.data_dir.is_absolute()
