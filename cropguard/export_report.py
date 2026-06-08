"""Structured JSON export for integrations and records."""

from __future__ import annotations

import json
from datetime import datetime
from typing import Any

from cropguard.advisor import build_treatment_plan, compute_urgency, estimate_treatment_cost
from cropguard.image_quality import ImageQualityReport
from cropguard.utils import is_healthy
from cropguard.weather_service import WeatherData


def build_json_report(
    *,
    class_key: str,
    info: dict[str, Any],
    confidence: float,
    results: list[dict[str, Any]],
    weather: WeatherData | None,
    city: str,
    quality: ImageQualityReport | None = None,
) -> str:
    healthy = is_healthy(class_key)
    urgency_label, urgency_score, _ = compute_urgency(
        healthy=healthy,
        severity=info.get("severity", "Medium"),
        confidence=confidence,
        disease_type=info.get("type", "Unknown"),
        weather=weather,
    )
    medicines = [
        m for m in (info.get("medicines") or [])
        if m.get("name") != "No chemical cure available"
    ]

    payload = {
        "app": "CropGuard AI",
        "version": "3.0.0",
        "generated_at": datetime.now().isoformat(),
        "location": city or None,
        "detection": {
            "class_key": class_key,
            "common_name": info.get("common_name"),
            "crop": info.get("crop"),
            "type": info.get("type"),
            "severity": info.get("severity"),
            "confidence_pct": round(confidence, 2),
            "healthy": healthy,
            "urgency": {"label": urgency_label, "score": urgency_score},
            "top_predictions": results,
        },
        "recommendations": {
            "cause": info.get("cause"),
            "symptoms": info.get("symptoms"),
            "medicines": medicines,
            "organic_alternatives": info.get("organic_alternatives"),
            "prevention": info.get("prevention"),
            "do_not": info.get("do_not"),
            "best_spray_time": info.get("best_spray_time"),
            "treatment_plan": build_treatment_plan(info, confidence),
            "estimated_cost_inr": estimate_treatment_cost(medicines),
        },
        "weather": (
            {
                "city": weather.city,
                "temp_c": weather.temp,
                "humidity_pct": weather.humidity,
                "description": weather.description,
            }
            if weather
            else None
        ),
        "image_quality": (
            {
                "score": quality.score,
                "brightness": quality.brightness_label,
                "sharpness": quality.sharpness_label,
                "ready_for_ai": quality.ready_for_ai,
            }
            if quality
            else None
        ),
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)
