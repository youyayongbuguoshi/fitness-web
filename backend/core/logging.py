import logging
import sys

from core.config import settings

SENSITIVE_KEYS = {"password", "api_key", "token", "secret", "authorization"}


def configure_logging() -> None:
    level = logging.DEBUG if settings.is_development else logging.INFO
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"
    )
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(level)

    for name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        logging.getLogger(name).handlers.clear()
        logging.getLogger(name).propagate = True
