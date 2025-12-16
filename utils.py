#!/usr/bin/env python3

import logging
import random
import time

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

#Utility Functions
def health_check(service_name: str = "apache2") -> bool:
    
    """Simulated health check for a service.
    In production, this could be: systemctl status checks, API health endpoint, Custom monitoring"""
    
    #Simulate work
    time.sleep(random.uniform(0.5, 1.5))
    
    #Randomly simulate success/failure
    healthy = random.choice([True, True, True, False])  #Mostly healthy
    if healthy:
        logger.info(f"{service_name} is healthy")
    else:
        logger.warning(f"{service_name} is unhealthy")
    return healthy

