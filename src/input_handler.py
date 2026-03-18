"""
input_handler.py
----------------
Handles all user input — either from a file path (CLI argument)
or from text pasted directly into the terminal.
"""

import sys
import os
from src.logger import log_info, log_error, log_success


def get_notes() -> str:
    """
    Returns the study notes as a plain string.
    Source: CLI file argument OR interactive paste.
    """
    if len(sys.argv) > 1:
        return _load_from_file(sys.argv[1])
    else:
        return _load_from_paste()


def _load_from_file(filepath: str) -> str:
    """Read and return contents of a .txt file."""
    if not os.path.exists(filepath):
        log_error(f"File not found: '{filepath}'")
        sys.exit(1)

    if not filepath.endswith(".txt"):
        log_error("Only .txt files are supported.")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    log_success(f"Notes loaded from file: {filepath}")
    log_info(f"Total characters read: {len(content)}")
    return content


def _load_from_paste() -> str:
    """Accept multi-line pasted input from the terminal."""
    print()
    print("  📝  Paste your study notes below.")
    print("  Press ENTER twice when you are done:\n")

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line == "":
            break
        lines.append(line)

    content = "\n".join(lines)
    log_success(f"Notes received. Total characters: {len(content)}")
    return content
