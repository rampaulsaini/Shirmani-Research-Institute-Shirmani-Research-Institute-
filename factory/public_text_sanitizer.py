"""Redact payment/contact identifiers before untrusted source text becomes a draft artifact."""
from __future__ import annotations

import re

_PATTERNS = (
    (re.compile(r"(?i)upi://pay[^\s<>\"'\x60]*"), "[UPI_PAYMENT_URI_REDACTED]"),
    (re.compile(r"(?i)(?:https?://)?(?:www\.)?(?:paypal\.me|paytm\.me|rzp\.io|razorpay\.com/pay)/[^\s<>\"'\x60]*"), "[PAYMENT_LINK_REDACTED]"),
    # Matches both email addresses and UPI virtual payment addresses.
    (re.compile(r"(?i)\b[\w.+-]{2,}@[a-z0-9.-]{2,}\b"), "[EMAIL_OR_PAYMENT_ID_REDACTED]"),
    # Indian mobile numbers, optionally prefixed with +91.
    (re.compile(r"(?<!\\d)(?:\\+91[\\s-]?)?[6-9]\\d{4}[\\s-]?\\d{5}(?!\\d)"), "[PHONE_NUMBER_REDACTED]"),
)


def sanitize_public_source_text(value: object) -> str:
    """Return readable source text without copying payment or personal contact identifiers."""
    text = str(value or "")
    for pattern, replacement in _PATTERNS:
        text = pattern.sub(replacement, text)
    return text
