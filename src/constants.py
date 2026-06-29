"""
This module contains all the constant values used throughout the project.
"""

from pathlib import Path

# ==========================
# Project Root
# ==========================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ==========================
# Configuration Directory
# ==========================

CONFIG_DIR = PROJECT_ROOT / "config"

CONFIG_FILE_PATH = CONFIG_DIR / "config.yaml"
SCHEMA_FILE_PATH = CONFIG_DIR / "schema.yaml"

# ==========================
# Artifacts Directory
# ==========================

ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"

# ==========================
# Saved Models Directory
# ==========================

SAVED_MODELS_DIR = PROJECT_ROOT / "saved_models"

# ==========================
# Logs Directory
# ==========================

LOGS_DIR = PROJECT_ROOT / "logs"

# ==========================
# Notebook Directory
# ==========================

NOTEBOOK_DIR = PROJECT_ROOT / "notebook"