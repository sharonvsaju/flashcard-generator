"""
generator.py
------------
Core AI module. Sends study notes to Groq AI and
parses the response into a structured list of flashcard dicts.

Each flashcard follows this schema:
    {
        "question":   str,
        "answer":     str,
        "topic":      str,
        "difficulty": str  ("easy" | "medium" | "hard")
    }
"""

import re
import json
from groq import Groq

from src.config import MAX_FLASHCARDS
from src.logger import log_info, log_success, log_error, log_warning
import os


def generate_flashcards(notes_text: str) -> list[dict]:
    raw_response = _call_groq(notes_text)
    flashcards   = _parse_response(raw_response)
    return flashcards


def _build_prompt(notes_text: str) -> str:
    return f"""
You are an expert study assistant and educator.

Read the study notes below carefully and extract the most important concepts,
key terms, and definitions as flashcards.

Return ONLY a valid JSON array. No markdown. No explanation. No extra text.
Each object must have exactly these four fields:
  - "question"   : A clear question about the concept or term
  - "answer"     : A concise, accurate answer (1-3 sentences)
  - "topic"      : A short category label (e.g. "Machine Learning")
  - "difficulty" : One of "easy", "medium", or "hard"

Generate a maximum of {MAX_FLASHCARDS} flashcards.

Study Notes:
\"\"\"
{notes_text}
\"\"\"
"""


def _call_groq(notes_text: str) -> str:
    api_key = os.environ.get("GROQ_API_KEY", "")
    if not api_key:
        log_error("Groq API key not set.")
        log_error("Set it via:  $env:GROQ_API_KEY='your_key'")
        raise EnvironmentError("Missing GROQ_API_KEY.")

    log_info("Sending notes to Groq AI (llama-3.3-70b)...")
    client   = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model    = "llama-3.3-70b-versatile",
        messages = [{"role": "user", "content": _build_prompt(notes_text)}]
    )
    log_success("Response received from Groq.")
    return response.choices[0].message.content.strip()


def _parse_response(raw: str) -> list[dict]:
    cleaned = re.sub(r"^```(?:json)?", "", raw).strip()
    cleaned = re.sub(r"```$", "", cleaned).strip()

    try:
        flashcards = json.loads(cleaned)
        _validate(flashcards)
        log_success(f"{len(flashcards)} flashcards generated successfully.")
        return flashcards
    except json.JSONDecodeError as e:
        log_error(f"Failed to parse response as JSON: {e}")
        log_warning("Raw response was:\n" + raw[:500])
        return []


def _validate(flashcards: list):
    required_fields = {"question", "answer", "topic", "difficulty"}
    for i, card in enumerate(flashcards):
        missing = required_fields - card.keys()
        if missing:
            log_warning(f"Card {i+1} is missing fields: {missing}")