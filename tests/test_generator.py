"""
tests/test_generator.py
-----------------------
Unit tests for the flashcard generator core functions.
Run with: python -m pytest tests/
"""

import json
import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.generator import _parse_response, _validate
from src.file_handler import save_json, load_json


# ── _parse_response tests ──────────────────────────────────────────────────────

class TestParseResponse:

    def test_valid_json_array(self):
        raw = json.dumps([
            {"question": "Q1", "answer": "A1", "topic": "T1", "difficulty": "easy"}
        ])
        result = _parse_response(raw)
        assert len(result) == 1
        assert result[0]["question"] == "Q1"

    def test_strips_markdown_fences(self):
        raw = '```json\n[{"question":"Q","answer":"A","topic":"T","difficulty":"easy"}]\n```'
        result = _parse_response(raw)
        assert len(result) == 1

    def test_returns_empty_on_invalid_json(self):
        result = _parse_response("This is not JSON at all.")
        assert result == []

    def test_multiple_cards(self):
        cards = [
            {"question": f"Q{i}", "answer": f"A{i}", "topic": "T", "difficulty": "easy"}
            for i in range(5)
        ]
        result = _parse_response(json.dumps(cards))
        assert len(result) == 5


# ── file_handler tests ─────────────────────────────────────────────────────────

class TestFileHandler:

    def test_save_and_load(self, tmp_path):
        cards = [{"question": "Q", "answer": "A", "topic": "T", "difficulty": "easy"}]
        filepath = str(tmp_path / "test_output.json")

        success = save_json(cards, filepath)
        assert success is True

        loaded = load_json(filepath)
        assert loaded == cards

    def test_load_missing_file(self):
        result = load_json("non_existent_file.json")
        assert result == []

    def test_save_creates_directory(self, tmp_path):
        cards = [{"question": "Q", "answer": "A", "topic": "T", "difficulty": "easy"}]
        filepath = str(tmp_path / "subdir" / "output.json")
        success = save_json(cards, filepath)
        assert success is True
        assert os.path.exists(filepath)
