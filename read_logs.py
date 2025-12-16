#!/usr/bin/env python3

#Read syslog and print lines containing "error"
with open("/var/log/syslog", "r") as file:
    for line in file:
        if "error" in line.lower():
            print(line.strip())
