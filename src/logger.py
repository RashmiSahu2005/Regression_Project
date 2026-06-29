"""
Configures application-wide logging.
"""

import logging
import os
from datetime import datetime
from src.constants import LOGS_DIR

# Create a unique log file name using current timestamp
LOG_FILE = f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

# Project root directory
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Logs directory
LOGS_DIR = os.path.join(PROJECT_ROOT, "logs")
os.makedirs(LOGS_DIR, exist_ok=True)

# Full log file path
LOG_FILE_PATH = os.path.join(LOGS_DIR, LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s] %(levelname)s | %(filename)s:%(lineno)d | %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)