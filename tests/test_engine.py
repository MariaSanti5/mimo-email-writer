"""Tests for Email Writer Engine."""
import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from utils.helpers import validate_email_data, get_template, format_email, generate_subject_variants
from core.engine import EmailWriterEngine, TONE_INSTRUCTIONS


class TestHelpers:
    def test_validate_email_data_valid(self):
        is_valid, error = validate_email_data({"context": "Hello", "tone": "professional"})
        assert is_valid is True
        assert error == ""

    def test_validate_email_data_missing_context(self):
        is_valid, error = validate_email_data({"tone": "professional"})
        assert is_valid is False
        assert "Context is required" in error

    def test_validate_email_data_invalid_tone(self):
        is_valid, error = validate_email_data({"context": "Hi", "tone": "invalid"})
        assert is_valid is False
        assert "Invalid tone" in error

    def test_get_template(self):
        tpl = get_template("introduction")
        assert "Hi" in tpl

    def test_get_template_unknown(self):
        tpl = get_template("nonexistent")
        assert tpl == ""

    def test_format_email(self):
        tpl = "Hi {recipient}, your order {order_id} is ready."
        result = format_email(tpl, {"recipient": "John", "order_id": "12345"})
        assert "Hi John" in result
        assert "12345" in result

    def test_subject_variants(self):
        variants = generate_subject_variants("Meeting Update")
        assert len(variants) == 4
        assert variants[0] == "Meeting Update"


class TestEngine:
    def test_engine_init(self):
        engine = EmailWriterEngine(api_key="test-key")
        assert engine.api_key == "test-key"

    def test_engine_init_from_env(self):
        os.environ["MIMO_API_KEY"] = "env-key"
        engine = EmailWriterEngine()
        assert engine.api_key == "env-key"
        del os.environ["MIMO_API_KEY"]

    def test_tone_instructions(self):
        assert "professional" in TONE_INSTRUCTIONS
        assert "casual" in TONE_INSTRUCTIONS
        assert len(TONE_INSTRUCTIONS) >= 4


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
