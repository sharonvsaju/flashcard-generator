"""
logger.py
---------
Simple logging utility for consistent terminal output formatting.
"""

from datetime import datetime


def _timestamp():
    return datetime.now().strftime("%H:%M:%S")


def log_info(message: str):
    print(f"  [INFO  {_timestamp()}]  {message}")


def log_success(message: str):
    print(f"  [  ✅  {_timestamp()}]  {message}")


def log_warning(message: str):
    print(f"  [  ⚠️   {_timestamp()}]  {message}")


def log_error(message: str):
    print(f"  [  ❌  {_timestamp()}]  {message}")
