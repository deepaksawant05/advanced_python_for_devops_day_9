#!/usr/bin/env python3

import logging
import subprocess
import sys

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | service=apache2 | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Apache2 Service Check
def check_apache2_status():
    logger.info("Checking Apache2 service status")

    try:
        result = subprocess.run(
            ["systemctl", "is-active", "apache2"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False
        )

        status = result.stdout.strip()

        if status == "active":
            logger.info("Apache2 service is running")
            return True
        else:
            logger.error(f"Apache2 service is not running (status={status})")
            return False

    except Exception as exc:
        logger.critical(f"Failed to check Apache2 service: {exc}")
        return False

#Main Entry Point
def main():
    logger.info("Apache2 service monitoring started")

    if not check_apache2_status():
        logger.error("Apache2 health check failed")
        sys.exit(1)

    logger.info("Apache2 health check passed")


if __name__ == "__main__":
    main()

