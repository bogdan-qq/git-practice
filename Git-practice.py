#!/usr/bin/env python3
import datetime
import os

def write_log():
    """Записывает лог с временной меткой"""
    timestamp = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    log_entry = f"System started at [{timestamp}]\n"

    with open("system.log", "a") as log_file:
        log_file.write(log_entry)

    print("System OK.")
    print(f"Log entry added: {log_entry.strip()}")

if __name__ == "__main__":
    write_log()