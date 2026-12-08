import json

import pytest
import structlog

from bf_core.config import LoggingSettings
from bf_core.logging_setup import configure_logging


def test_json_logging_outputs_parseable_line(capsys):
    configure_logging(LoggingSettings(_env_file=None, level="INFO", json_format=True))

    structlog.get_logger().info("test_event")

    line = capsys.readouterr().out.strip()
    data = json.loads(line)
    assert data["event"] == "test_event"
    assert data["level"] == "info"


@pytest.fixture(autouse=True)
def reset_structlog():
    yield
    structlog.reset_defaults()
