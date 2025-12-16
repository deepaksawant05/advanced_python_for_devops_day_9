#!/usr/bin/env python3

import logging
import sys
from utils import health_check

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Main Execution
def main():
    service_name = "apache2"

    if health_check(service_name):
        logger.info(f"{service_name} passed health check")
    else:
        logger.error(f"{service_name} failed health check")
        sys.exit(1)

    logger.info("Automation completed successfully")

if __name__ == "__main__":
    main()

