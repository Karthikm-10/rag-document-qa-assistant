
import logging
from pathlib import Path

# Create logs folder
BASE_DIR = Path(__file__).resolve().parent
LOG_FOLDER = BASE_DIR / "logs"
LOG_FOLDER.mkdir(exist_ok=True)

LOG_FILE = LOG_FOLDER / "app.log"


def setup_logger():
    logger = logging.getLogger("rag_app")

    logger.setLevel(logging.INFO)

    # Avoid adding duplicate handlers
    if logger.handlers:
        return logger

    # File handler
    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    # Console handler
    console_handler = logging.StreamHandler()

    # Log format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


logger = setup_logger()
