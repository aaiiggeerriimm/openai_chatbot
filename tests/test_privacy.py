import os
import sys

# Allow importing from src/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from app.privacy import mask_pii


def test_email_is_masked():
    text, found = mask_pii("Write to john@example.com please")
    assert text == "Write to [EMAIL] please"
    assert "EMAIL" in found


def test_phone_is_masked():
    text, found = mask_pii("Call me at +123456789 today")
    assert text == "Call me at [PHONE] today"
    assert "PHONE" in found


def test_email_and_phone_together():
    original = "My name is John. Contact me at john@example.com or +123456789."
    text, found = mask_pii(original)
    assert text == "My name is John. Contact me at [EMAIL] or [PHONE]."
    assert found == ["EMAIL", "PHONE"]


def test_phone_with_spaces_and_dashes():
    text, _ = mask_pii("Phone: +7 701 123-45-67")
    assert "[PHONE]" in text
    assert "701" not in text


def test_text_without_pii_is_unchanged():
    text, found = mask_pii("How do I reset my password?")
    assert text == "How do I reset my password?"
    assert found == []


def test_short_numbers_are_not_masked():
    text, found = mask_pii("I have 3 orders and order number 12345")
    assert "[PHONE]" not in text
    assert found == []
