"""
Flashcard Generator from Notes
================================
Entry point for the application.
Run this file to start the tool.

Usage:
    python main.py                        # Paste notes manually
    python main.py samples/ml_notes.txt  # Load from file
"""

from src.input_handler import get_notes
from src.generator import generate_flashcards
from src.file_handler import save_json, load_json
from src.display import display_flashcards
from src.logger import log_info, log_error
import sys
import os


def main():
    log_info("Flashcard Generator started.")

    # Step 1: Get notes
    notes = get_notes()
    if not notes.strip():
        log_error("No notes provided. Exiting.")
        sys.exit(1)

    # Step 2: Generate flashcards via AI
    flashcards = generate_flashcards(notes)
    if not flashcards:
        log_error("No flashcards were generated. Please check your notes or API key.")
        sys.exit(1)

    # Step 3: Save to JSON
    output_path = os.path.join("output", "flashcards_output.json")
    save_json(flashcards, output_path)

    # Step 4: Display Q&A session
    display_flashcards(flashcards)

    log_info("Session complete.")


if __name__ == "__main__":
    main()
