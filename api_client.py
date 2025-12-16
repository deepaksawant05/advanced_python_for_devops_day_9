#!/usr/bin/env python3

import requests
import logging
import sys

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#API Configuration
API_URL = "https://api.github.com"
TIMEOUT_SECONDS = 5

#REST API Call
def fetch_api_data(url: str) -> dict:
    """
    Fetch data from REST API.

    :param url: API endpoint
    :return: JSON response
    """
    try:
        logger.info(f"Calling API: {url}")

        response = requests.get(url, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()

        logger.info("API call successful")
        return response.json()

    except requests.exceptions.Timeout:
        logger.error("API request timed out")
        raise

    except requests.exceptions.HTTPError as exc:
        logger.error(f"HTTP error occurred: {exc}")
        raise

    except requests.exceptions.RequestException as exc:
        logger.error(f"API request failed: {exc}")
        raise

#Main Entry Point
def main():
    try:
        data = fetch_api_data(API_URL)

        #Avoid dumping full response in production logs
        logger.info(f"GitHub API status: {data.get('current_user_url')}")

    except Exception:
        logger.critical("REST API call failed")
        sys.exit(1)

    logger.info("REST API automation completed successfully")

if __name__ == "__main__":
    main()

