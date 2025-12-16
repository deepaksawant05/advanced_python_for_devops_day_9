#!/usr/bin/env python3

import time
import logging
import sys

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Configuration
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 2

#Network Call
_attempt_counter = 0

def risky_operation():
    global _attempt_counter
    _attempt_counter += 1

    # Simulate transient failure for first 2 attempts
    if _attempt_counter < 3:
        raise ConnectionError("Temporary network failure")

    # Success on 3rd attempt
    return {"status": "success", "data": "Fetched data successfully"}


#Retry Logic
def fetch_data_with_retries(
    max_retries: int = MAX_RETRIES,
    delay_seconds: int = RETRY_DELAY_SECONDS
):
    """
    Attempts to execute a risky operation with retries.

    :param max_retries: Number of retry attempts
    :param delay_seconds: Delay between retries in seconds
    :raises RuntimeError: If all retries fail
    """
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"Attempt {attempt}/{max_retries} - Fetching data...")
            result = risky_operation()
            logger.info("Data fetched successfully")
            return result

        except ConnectionError as exc:
            logger.warning(
                f"Attempt {attempt} failed due to transient error: {exc}"
            )

            if attempt < max_retries:
                logger.info(f"Retrying in {delay_seconds} seconds...")
                time.sleep(delay_seconds)
            else:
                logger.error("All retry attempts exhausted")

    raise RuntimeError("Failed to fetch data after multiple retries")

#Production Best Practice
def main():
    try:
        fetch_data_with_retries()
    except Exception as exc:
        logger.critical(f"Pipeline failed: {exc}")
        sys.exit(1)

    logger.info("Pipeline completed successfully")

if __name__ == "__main__":
    main()

