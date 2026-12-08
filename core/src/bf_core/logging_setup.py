import logging

import structlog

from bf_core.config import LoggingSettings


def configure_logging(settings: LoggingSettings) -> None:
    # shortcut: stdlib logs (uvicorn, RQ) bypass structlog; add ProcessorFormatter with the API
    shared = [structlog.processors.add_log_level, structlog.processors.TimeStamper(fmt="iso")]

    if settings.json_format:
        processors = [
            *shared,
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer(),
        ]
    else:
        processors = [*shared, structlog.dev.ConsoleRenderer()]

    level = logging.getLevelNamesMapping()[settings.level]
    structlog.configure(
        processors=processors,
        wrapper_class=structlog.make_filtering_bound_logger(level),
    )
