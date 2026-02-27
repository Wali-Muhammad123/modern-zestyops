import logging
import sys
import json
from datetime import datetime
from typing import Any
from .config import settings  # Assuming you have a LOG_LEVEL in config


class StructuredFormatter(logging.Formatter):
    """
    Custom formatter to output logs in JSON format for production.
    """

    def format(self, record: logging.LogRecord) -> str:
        log_record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "funcName": record.funcName,
            "line": record.lineno,
        }

        # Capture extra fields if passed via extra={}
        if hasattr(record, "extra_info"):
            log_record["extra"] = record.extra_info

        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_record)


def setup_logging():
    """
    Configures the global logging strategy.
    """
    logger = logging.getLogger()

    # Set the log level based on environment settings
    log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
    logger.setLevel(log_level)

    # Remove existing handlers to avoid duplicate logs (FastAPI/Uvicorn quirk)
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)

    # Console Handler
    console_handler = logging.StreamHandler(sys.stdout)

    if settings.ENVIRONMENT == "production":
        # Use JSON formatting for Cloud logging/ELK
        console_handler.setFormatter(StructuredFormatter())
    else:
        # Use human-friendly formatting for local dev
        standard_formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        console_handler.setFormatter(standard_formatter)

    logger.addHandler(console_handler)

    # Optional: Suppress noisy third-party logs
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

    return logger


# Initialize once
log = logging.getLogger(__name__)