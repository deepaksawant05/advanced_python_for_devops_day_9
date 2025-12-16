#!/usr/bin/env python3
"""
DEMO-ONLY secrets loader.
⚠️ Do NOT use this pattern in production.
"""

import os
import logging
import sys

# -------------------------------------------------------------------
# Logging Configuration
# -------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

# -------------------------------------------------------------------
# DEMO Secret (Hardcoded - NOT FOR PRODUCTION)
# -------------------------------------------------------------------
DEMO_DB_PASSWORD = "devops_demo_password_123"


# -------------------------------------------------------------------
# Secrets Loader
# -------------------------------------------------------------------
def get_db_password() -> str:
    """
    Get DB password from environment variable.
    Falls back to DEMO password if not set.
    """
    db_password = os.getenv("DB_PASSWORD")

    if db_password:
        logger.info("DB_PASSWORD loaded from environment variable")
        return db_password

    logger.warning("DB_PASSWORD not set, using DEMO password (NOT secure)")
    return DEMO_DB_PASSWORD


# -------------------------------------------------------------------
# Main Entry Point
# -------------------------------------------------------------------
def main():
    try:
        db_password = get_db_password()

        # Never print or log the actual password
        logger.info("Database password retrieved successfully")

    except Exception as exc:
        logger.critical(f"Secrets loading failed: {exc}")
        sys.exit(1)

    logger.info("Secrets handling completed")


if __name__ == "__main__":
    main()

