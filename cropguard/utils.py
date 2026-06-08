"""Shared utility helpers."""

from __future__ import annotations

import html
import re
from typing import Any


def safe_text(value: Any) -> str:
    return str(value).encode("latin-1", errors="replace").decode("latin-1")


def escape_html(value: Any) -> str:
    return html.escape(str(value))


def format_class_label(label: str) -> str:
    return label.replace("___", " — ").replace("_", " ")


def format_class_short(label: str) -> str:
    return label.replace("___", " → ").replace("_", " ")


def is_healthy(label: str) -> bool:
    return "healthy" in label.lower()


def sanitize_city(city: str) -> str:
    cleaned = re.sub(r"[^\w\s\-.,]", "", city.strip())
    return cleaned[:80]


def confidence_level(conf: float) -> str:
    from cropguard.config import CONFIDENCE_LOW_THRESHOLD, CONFIDENCE_WARN_THRESHOLD

    if conf >= 80:
        return "high"
    if conf >= CONFIDENCE_WARN_THRESHOLD:
        return "medium"
    if conf >= CONFIDENCE_LOW_THRESHOLD:
        return "low"
    return "very_low"
