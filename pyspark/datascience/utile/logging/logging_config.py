import logging
import logging.config
from pathlib import Path

LOG_DIR = "/home/blacky/working/github-workspace/python/pyspark/datascience/logs"
COMPONENTS = ("main", "kafka", "airflow", "spark", "redis", "mongodb")


class BelowErrorFilter(logging.Filter):
    """Access log = everything below ERROR. Errors go to the error log only."""
    def filter(self, record):
        return record.levelno < logging.ERROR


def _pair(component):
    d = Path(LOG_DIR) / component
    d.mkdir(parents=True, exist_ok=True)
    return {
        f"{component}.access": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "filename": str(d / "access.log"),
            "when": "midnight",
            "backupCount": 14,
            "encoding": "utf-8",
            "level": "DEBUG",
            "formatter": "standard",
            "filters": ["below_error"],
        },
        f"{component}.error": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "filename": str(d / "error.log"),
            "when": "midnight",
            "backupCount": 30,
            "encoding": "utf-8",
            "level": "ERROR",
            "formatter": "verbose",
        },
    }


def setup_logging(level="INFO", console=True):
    handlers = {}
    for c in COMPONENTS:
        handlers.update(_pair(c))

    if console:
        handlers["console"] = {
            "class": "logging.StreamHandler",
            "stream": "ext://sys.stdout",
            "level": level,
            "formatter": "standard",
        }

    loggers = {}
    for c in COMPONENTS:
        h = [f"{c}.access", f"{c}.error"]
        if console:
            h.append("console")
        loggers[f"app.{c}"] = {"handlers": h, "level": level, "propagate": False}

    logging.config.dictConfig({
        "version": 1,
        "disable_existing_loggers": False,
        "filters": {
            "below_error": {"()": BelowErrorFilter},
        },
        "formatters": {
            "standard": {
                "format": "%(asctime)s %(levelname)s [%(name)s] %(message)s",
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
            "verbose": {
                "format": ("%(asctime)s %(levelname)s [%(name)s] "
                           "%(filename)s:%(lineno)d %(funcName)s %(message)s"),
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
        },
        "handlers": handlers,
        "loggers": loggers,
        "root": {"handlers": ["console"] if console else [], "level": "WARNING"},
    })


def get_logger(component):
    return logging.getLogger(f"app.{component}")