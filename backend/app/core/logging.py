import logging
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

LOG_FILE = LOG_DIR / "app.log"


# ---------------------------------------------------------------------------
# Logging configuration
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | "
        "%(name)s | "
        "%(filename)s | "
        "%(levelname)s | "
        "%(message)s"
    ),
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        TimedRotatingFileHandler(
            LOG_FILE,
            when="midnight",
            backupCount=14,
            encoding="utf-8",
        ),
        logging.StreamHandler(),
    ],
)


# ---------------------------------------------------------------------------
# Application logger
# ---------------------------------------------------------------------------

logger = logging.getLogger("app")