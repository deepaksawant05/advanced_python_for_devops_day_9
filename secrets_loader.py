#!/usr/bin/env python3

import os
import logging
import sys

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Secrets Loader
def get_secret(secret_name: str) -> str:

    value = os.getenv(secret_name)

    if not value:
        logger.critical(f"Required secret not set: {secret_name}")
        raise RuntimeError(f"{secret_name} not set")

    logger.info(f"Secret '{secret_name}' loaded successfully")
    return value

#Main Entry Point
def main():
    try:
        db_password = get_secret("DB_PASSWORD")
        #Never log secret values!
        logger.info("Database password retrieved securely")

    except Exception as exc:
        logger.error(f"Secrets loading failed: {exc}")
        sys.exit(1)

    logger.info("Secrets loaded successfully")

if __name__ == "__main__":
    main()

