
import os
from pathlib import Path

from dotenv import load_dotenv


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load local environment variables.
# Existing GitHub Actions variables are not overwritten.
load_dotenv(PROJECT_ROOT / ".env", override=False)


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

BASE_URL = os.getenv(
    "BASE_URL",
    "https://snooker-management-sooty.vercel.app/#home",
).rstrip("/")


# ============================================================
# CREDENTIAL CONFIGURATION
# ============================================================

def required_credential(name: str) -> str:
    """
    Retrieve a required environment variable.

    Works with both local .env files and GitHub Actions secrets.
    """

    value = os.getenv(name)

    if not value or not value.strip():
        raise RuntimeError(
            f"Missing required environment variable: {name}"
        )

    return value.strip()
