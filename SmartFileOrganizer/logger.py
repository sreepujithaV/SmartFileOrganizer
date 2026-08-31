"""
logger.py
Logging utility for Smart File Organizer.
"""

import logging
import os

# Create logs directory if it doesn't exist
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "file_organizer.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def log_message(message):
    """
    Write a message to the log file.
    """
    logging.info(message)


def log_error(message):
    """
    Write an error message to the log file.
    """
    logging.error(message)