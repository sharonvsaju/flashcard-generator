"""
config.py
---------
Central configuration for the Flashcard Generator.
Modify values here to change app behaviour without touching core logic.
"""

import os

# ── AI Model Settings ──────────────────────────────────────────────────────────
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
GEMINI_MODEL   = "gemini-2.0-flash"

# ── Output Settings ────────────────────────────────────────────────────────────
OUTPUT_DIR         = "output"
OUTPUT_FILE        = "flashcards_output.json"
OUTPUT_FULL_PATH   = os.path.join(OUTPUT_DIR, OUTPUT_FILE)

# ── Flashcard Settings ─────────────────────────────────────────────────────────
MAX_FLASHCARDS     = 20     # Max number of cards to generate per session
MIN_FLASHCARDS     = 3      # Warn if fewer than this are generated

# ── Display Settings ───────────────────────────────────────────────────────────
SEPARATOR_WIDTH    = 58     # Width of separator lines in terminal display
APP_NAME           = "📚  Flashcard Generator"
APP_VERSION        = "1.0.0"
