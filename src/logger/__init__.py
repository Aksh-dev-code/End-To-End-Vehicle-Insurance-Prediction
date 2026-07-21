import logging
import os
from logging.handlers import RotatingFileHandler
from datetime import datetime

# ==========================
# Constants
# ==========================
LOG_DIR = "logs"
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
MAX_LOG_SIZE = 5 * 1024 * 1024  # 5 MB
BACKUP_COUNT = 3

# ==========================
# Project Root
# ==========================
# If logger.py is inside src/, this points to the project root.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create logs directory
log_dir_path = os.path.join(BASE_DIR, LOG_DIR)
os.makedirs(log_dir_path, exist_ok=True)

# Full log file path
log_file_path = os.path.join(log_dir_path, LOG_FILE)


def configure_logger():
    # Print paths for debugging
    print(f"Project Root : {BASE_DIR}")
    print(f"Logs Folder  : {log_dir_path}")
    print(f"Log File     : {log_file_path}")

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate handlers
    if logger.hasHandlers():
        logger.handlers.clear()

    formatter = logging.Formatter(
        "[ %(asctime)s ] %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
    )

    # File Handler
    file_handler = RotatingFileHandler(
        filename=log_file_path,
        maxBytes=MAX_LOG_SIZE,
        backupCount=BACKUP_COUNT,
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


configure_logger()

# Test log
logging.info("Logger initialized successfully.")