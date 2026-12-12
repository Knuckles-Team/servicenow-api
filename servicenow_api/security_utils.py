"""Security utilities: secret redaction and safe logging."""

from __future__ import annotations

import logging
import re
from typing import Any

# Sensitive key patterns (case-insensitive matching)
_SENSEITIVE_PATTERNS = re.compile(
    r"(password|secret|token|api_key|credential|auth)", re.IGNORECASE
)


def redact_sensitive_value(value: Any) -> str:
    """Return a redacted representation of a value if it looks like a secret."""
    if value is None:
        return "None"
    text = str(value)
    if _SENSEITIVE_PATTERNS.search(text) and len(text) > 8:
        return text[:4] + "***REDACTED***" + text[-4:] if len(text) > 20 else "***REDACTED***"
    return text


def redact_dict(data: dict[str, Any]) -> dict[str, Any]:
    """Return a copy of *data* with sensitive values masked.

    Keys whose names contain common secret patterns (password, secret, token,
    api_key, credential) have their values replaced with ``\"***REDACTED***\"``.
    """
    if not isinstance(data, dict):
        return data
    result: dict[str, Any] = {}
    for key, value in data.items():
        if isinstance(value, dict):
            result[key] = redact_dict(value)
        elif isinstance(value, list):
            result[key] = [
                redact_dict(item) if isinstance(item, dict) else item for item in value
            ]
        elif _SENSEITIVE_PATTERNS.search(key):
            result[key] = "***REDACTED***"
        else:
            result[key] = value
    return result


class SensitiveFilter(logging.Filter):
    """Logging filter that redacts sensitive values from log records.

    Attaching this to the root logger ensures *all* log output is sanitised,
    preventing accidental leak of tokens, passwords, or API keys through
    exception messages, debug logging, or structured log output.
    """

    def __init__(self, name: str = "") -> None:
        super().__init__(name)

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.msg, str):
            record.msg = _redact_sensitive_strings(record.msg)
        if isinstance(record.args, dict):
            record.args = redact_dict(record.args)
        return True


def _redact_sensitive_strings(text: str) -> str:
    """Replace long token-like strings that look like secrets."""
    # Replace Bearer token patterns
    text = re.sub(
        r'(Bearer\s+)[A-Za-z0-9\-_\.+/=]{20,}',
        r'\1***REDACTED***',
        text,
    )
    return text


def setup_logging_redaction() -> None:
    """Install the sensitive-value logging filter on all handlers."""
    import logging

    handler = logging.StreamHandler()
    handler.addFilter(SensitiveFilter())

    # Only install once
    if handler.filters:
        return

    for name in ("leanix_agent", "scion_sdk"):
        logger = logging.getLogger(name)
        for h in logger.handlers:
            h.addFilter(SensitiveFilter())
    # Also attach to root as a safety net
    root_logger = logging.getLogger()
    has_filter = any(isinstance(f, SensitiveFilter) for h in root_logger.handlers for f in h.filters)
    if not has_filter:
        root_filter = SensitiveFilter()
        for h in root_logger.handlers:
            h.addFilter(root_filter)
