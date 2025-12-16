#!/usr/bin/env python3

import logging
from threading import Thread
import time
import random

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Task Function
def task(name: str):
    logger.info(f"Task {name} started")
    # Simulate work
    time.sleep(random.uniform(1, 3))
    logger.info(f"Task {name} completed")

#Main Execution
def main():
    task_count = 5  #Number of concurrent tasks
    threads = []

    logger.info("Starting concurrent tasks")

    for i in range(task_count):
        t = Thread(target=task, args=(f"Task-{i+1}",))
        t.start()
        threads.append(t)

    #Wait for all threads to finish
    for t in threads:
        t.join()

    logger.info("All concurrent tasks completed successfully")

if __name__ == "__main__":
    main()

