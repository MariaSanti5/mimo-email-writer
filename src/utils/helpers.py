"""
Helper functions for email writer.
"""
import json
import os
from typing import Optional

EMAIL_TEMPLATES = {
    "introduction": "Hi {recipient},\n\nI'm reaching out to introduce myself and...",
    "followup": "Hi {recipient},\n\nI wanted to follow up on my previous email regarding...",
    "thankyou": "Hi {recipient},\n\nThank you so much for...",
    "meeting_request": "Hi {recipient},\n\nI'd like to schedule a meeting to discuss...",
    "proposal": "Hi {recipient},\n\nI'm writing to propose...",
}


def get_template(name: str) -> str:
    """Get an email template by name."""
    return EMAIL_TEMPLATES.get(name, "")


def load_templates_from_file(path: str) -> dict:
    """Load templates from a JSON file."""
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {}


def format_email(template: str, variables: dict) -> str:
    """Format an email template with variables."""
    result = template
    for key, value in variables.items():
        result = result.replace(f"{{{key}}}", str(value))
    return result


def validate_email_data(data: dict) -> tuple:
    """Validate email input data. Returns (is_valid, error_message)."""
    if not data.get("context"):
        return False, "Context is required"
    tone = data.get("tone", "professional")
    valid_tones = ["professional", "casual", "urgent", "friendly", "persuasive"]
    if tone not in valid_tones:
        return False, f"Invalid tone. Must be one of: {valid_tones}"
    return True, ""


def generate_subject_variants(base_subject: str) -> list:
    """Generate subject line variants for A/B testing."""
    prefixes = ["Re:", "Fwd:", "Quick:", "Update:"]
    variants = [base_subject]
    for prefix in prefixes[:3]:
        variants.append(f"{prefix} {base_subject}")
    return variants
