import re

# Email: something@something.something
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

# Phone: optional +, then digits that may be separated by spaces, dashes, dots or brackets.
# Requires at least 7 digits in total so ordinary short numbers are not masked.
PHONE_PATTERN = re.compile(r"(?<![\w])\+?\d[\d\s\-().]{5,}\d(?![\w])")


def _count_digits(text):
    return sum(ch.isdigit() for ch in text)


def _mask_phone(match):
    # Mask only if the match really looks like a phone number (7 to 15 digits).
    digits = _count_digits(match.group(0))
    if 7 <= digits <= 15:
        return "[PHONE]"
    return match.group(0)


def mask_pii(text):
    """Replace emails and phone numbers with placeholders.

    Returns a tuple: (masked_text, found), where found is a list of
    the kinds of PII that were detected, for example ["EMAIL", "PHONE"].
    """
    if not isinstance(text, str):
        raise ValueError("Text must be a string.")

    found = []

    # Emails first, so digits inside an email are not seen as a phone number.
    if EMAIL_PATTERN.search(text):
        found.append("EMAIL")
        text = EMAIL_PATTERN.sub("[EMAIL]", text)

    masked = PHONE_PATTERN.sub(_mask_phone, text)
    if masked != text:
        found.append("PHONE")

    return masked, found
  
