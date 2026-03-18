"""
file_handler.py
---------------
Handles reading and writing of flashcard JSON files.
All file I/O is isolated here for easy modification or extension.
"""

import json
import os
from src.logger import log_success, log_error, log_info


def save_json(flashcards: list[dict], filepath: str) -> bool:
    """
    Save flashcards list to a JSON file.
    Creates the output directory if it doesn't exist.
    Returns True on success, False on failure.
    """
    try:
        directory = os.path.dirname(filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            log_info(f"Created output directory: {directory}/")

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(flashcards, f, indent=2, ensure_ascii=False)

        log_success(f"Flashcards saved to → {filepath}")
        return True

    except IOError as e:
        log_error(f"Could not save file: {e}")
        return False


def load_json(filepath: str) -> list[dict]:
    """
    Load and return flashcards from an existing JSON file.
    Returns an empty list if the file cannot be read.
    """
    if not os.path.exists(filepath):
        log_error(f"File not found: {filepath}")
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        log_success(f"Loaded {len(data)} flashcards from {filepath}")
        return data
    except (json.JSONDecodeError, IOError) as e:
        log_error(f"Could not read file: {e}")
        return []
