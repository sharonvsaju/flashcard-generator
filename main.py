from src.input_handler import get_notes
from src.generator import generate_flashcards
from src.file_handler import save_json, load_json
from src.display import display_flashcards
from src.logger import log_info, log_error
import sys
import os


def main():
    log_info("Flashcard Generator started.")

    # ── Review mode: load existing JSON and replay ──────────
    if "--review" in sys.argv:
        idx = sys.argv.index("--review")
        if idx + 1 < len(sys.argv) and not sys.argv[idx + 1].startswith("--"):
            filepath = sys.argv[idx + 1]
        else:
            filepath = os.path.join("output", "flashcards_output.json")

        log_info(f"Review mode: loading flashcards from {filepath}")
        flashcards = load_json(filepath)

        if not flashcards:
            log_error("No flashcards found. Generate some first.")
            sys.exit(1)

        display_flashcards(flashcards)
        log_info("Review session complete.")
        return

    # ── Normal mode: generate from notes ────────────────────
    notes = get_notes()
    if not notes.strip():
        log_error("No notes provided. Exiting.")
        sys.exit(1)

    flashcards = generate_flashcards(notes)
    if not flashcards:
        log_error("No flashcards were generated. Please check your notes or API key.")
        sys.exit(1)

    output_path = os.path.join("output", "flashcards_output.json")
    save_json(flashcards, output_path)

    display_flashcards(flashcards)
    log_info("Session complete.")


if __name__ == "__main__":
    main()