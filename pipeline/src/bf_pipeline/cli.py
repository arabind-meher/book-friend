import structlog

from bf_core.config import get_logging_settings
from bf_core.logging_setup import configure_logging


def main() -> None:
    configure_logging(get_logging_settings())
    structlog.get_logger().info("cli_started")
