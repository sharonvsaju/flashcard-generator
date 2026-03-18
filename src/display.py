"""
display.py
----------
Handles all terminal display logic for the flashcard Q&A session.
Completely decoupled from AI generation and file handling.
"""

from src.config import SEPARATOR_WIDTH, APP_NAME, APP_VERSION
from src.logger import log_info


# ── Colour codes for terminal output ──────────────────────────────────────────
class Colour:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    CYAN   = "\033[96m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    RED    = "\033[91m"
    DIM    = "\033[2m"


def display_flashcards(flashcards: list[dict]):
    """
    Run the interactive terminal Q&A session.
    Shows each question, waits for user input, reveals the answer,
    and tracks the score.
    """
    total = len(flashcards)
    _print_header(total)

    score    = 0
    answered = 0

    for i, card in enumerate(flashcards, 1):
        result = _display_card(card, i, total)

        if result == "quit":
            break
        elif result == "skip":
            pass
        elif result == "correct":
            score += 1
            answered += 1
        else:
            answered += 1

    _print_summary(score, answered, total)


# ── Private helpers ────────────────────────────────────────────────────────────

def _print_header(total: int):
    sep = "═" * SEPARATOR_WIDTH
    print(f"\n{Colour.CYAN}{sep}{Colour.RESET}")
    print(f"{Colour.BOLD}  {APP_NAME}  v{APP_VERSION}{Colour.RESET}")
    print(f"  Total Cards : {total}")
    print(f"  Controls    : ENTER = reveal  │  s = skip  │  q = quit")
    print(f"{Colour.CYAN}{sep}{Colour.RESET}\n")


def _display_card(card: dict, index: int, total: int) -> str:
    """
    Display a single flashcard and return the result:
    'correct' | 'incorrect' | 'skip' | 'quit'
    """
    question   = card.get("question",   "No question")
    answer     = card.get("answer",     "No answer")
    topic      = card.get("topic",      "General")
    difficulty = card.get("difficulty", "medium")

    diff_colour = {
        "easy":   Colour.GREEN,
        "medium": Colour.YELLOW,
        "hard":   Colour.RED
    }.get(difficulty.lower(), Colour.YELLOW)

    # ── Print question block ──
    print(f"  {Colour.DIM}Card {index} of {total}{Colour.RESET}  "
          f"│  Topic: {Colour.CYAN}{topic}{Colour.RESET}  "
          f"│  Difficulty: {diff_colour}{difficulty.upper()}{Colour.RESET}")
    print(f"  {'─' * (SEPARATOR_WIDTH - 2)}")
    print(f"  {Colour.BOLD}❓  {question}{Colour.RESET}\n")

    action = input("  → ").strip().lower()

    if action == "q":
        print(f"\n  {Colour.YELLOW}Quitting session...{Colour.RESET}")
        return "quit"

    if action == "s":
        print(f"  ⏭️   Skipped.\n")
        _print_divider()
        return "skip"

    # Reveal answer
    print(f"\n  {Colour.GREEN}✅  {answer}{Colour.RESET}\n")

    got_it = input("  Did you get it right? (y / n): ").strip().lower()
    _print_divider()

    return "correct" if got_it == "y" else "incorrect"


def _print_divider():
    print(f"  {'─' * (SEPARATOR_WIDTH - 2)}\n")


def _print_summary(score: int, answered: int, total: int):
    sep = "═" * SEPARATOR_WIDTH
    pct = round((score / answered) * 100) if answered > 0 else 0

    if pct >= 80:
        grade, colour = "Excellent! 🎉", Colour.GREEN
    elif pct >= 50:
        grade, colour = "Good effort! 💪", Colour.YELLOW
    else:
        grade, colour = "Keep revising! 📖", Colour.RED

    print(f"{Colour.CYAN}{sep}{Colour.RESET}")
    print(f"  🎯  Session Complete")
    print(f"  Score   : {score} / {answered}  ({pct}%)")
    print(f"  Skipped : {total - answered}")
    print(f"  Result  : {colour}{grade}{Colour.RESET}")
    print(f"{Colour.CYAN}{sep}{Colour.RESET}\n")
    log_info(f"Final score: {score}/{answered} ({pct}%)")
