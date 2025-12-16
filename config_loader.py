#!/usr/bin/env python3

import json
import yaml
import logging
import sys
from pathlib import Path

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Config Loader
def load_config(config_path: str) -> dict:

    path = Path(config_path) 

    if not path.exists():
        logger.critical(f"Config file not found: {config_path}")
        sys.exit(1)

    try:
        if path.suffix == ".json":
            logger.info("Loading JSON configuration")
            with open(path) as f:
                return json.load(f)

        elif path.suffix in (".yaml", ".yml"):
            logger.info("Loading YAML configuration")
            with open(path) as f:
                return yaml.safe_load(f)

        else:
            logger.critical("Unsupported config format (use .json or .yaml)")
            sys.exit(1)

    except Exception as exc:
        logger.critical(f"Failed to load config: {exc}")
        sys.exit(1)

#Main Entry Point
def main():
    if len(sys.argv) != 2:
        logger.error("Usage: config_loader.py <config.json|config.yaml>")
        sys.exit(1)

    config_file = sys.argv[1]
    config = load_config(config_file)

    logger.info(f"Environment: {config.get('environment')}")
    logger.info(f"Service Name: {config.get('service_name')}")
    logger.info(f"Port: {config.get('port')}")
    logger.info("Configuration loaded successfully")


if __name__ == "__main__":
    main()

