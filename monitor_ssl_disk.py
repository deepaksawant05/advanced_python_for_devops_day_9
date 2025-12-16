#!/usr/bin/env python3

import logging
import socket
import ssl
from datetime import datetime, timezone
import shutil
import sys

#Logging Configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

#SSL Expiry Checker
def check_ssl_expiry(hostname: str, port: int = 443) -> int:
    
    try:
        context = ssl.create_default_context()
        with socket.create_connection((hostname, port)) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                expiry_date = datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z")
                
                # Convert to timezone-aware UTC
                expiry_date = expiry_date.replace(tzinfo=timezone.utc)
                now = datetime.now(timezone.utc)
                
                delta = expiry_date - now
                logger.info(f"SSL certificate for {hostname} expires in {delta.days} days")
                return delta.days
    except Exception as e:
        logger.error(f"Failed to check SSL for {hostname}: {e}")
        return -1

#Disk Usage Checker
def check_disk_usage(path: str = "/") -> dict:

    try:
        total, used, free = shutil.disk_usage(path)
        percent_used = (used / total) * 100
        logger.info(f"Disk usage for {path}: {percent_used:.2f}%")
        return {"total": total, "used": used, "free": free, "percent_used": percent_used}
    except Exception as e:
        logger.error(f"Failed to check disk usage for {path}: {e}")
        return {}

#Main Execution
def main():
    #List of hostnames to check SSL
    hosts = ["github.com", "google.com"]

    for host in hosts:
        days_left = check_ssl_expiry(host)
        if 0 <= days_left <= 30:
            logger.warning(f"SSL certificate for {host} will expire in {days_left} days!")

    #Disk usage monitoring
    paths = ["/", "/var"]
    for path in paths:
        usage = check_disk_usage(path)
        if usage and usage.get("percent_used", 0) >= 80:
            logger.warning(f"Disk usage high for {path}: {usage['percent_used']:.2f}%")

    logger.info("Monitoring completed successfully")

if __name__ == "__main__":
    main()

