"""Analytics aggregations for the farm dashboard."""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from typing import Any

from cropguard.database import get_history


def build_dashboard_data(db_path: Any) -> dict[str, Any]:
    history = get_history(db_path, limit=500)
    if not history:
        return {"empty": True}

    crop_counts = Counter(row["crop"] for row in history)
    disease_counts = Counter(
        row["disease"] for row in history if "healthy" not in row["disease"].lower()
    )
    severity_counts = Counter(row.get("severity") or "Unknown" for row in history)
    type_counts: Counter[str] = Counter()

    # Infer type from disease name patterns (fallback)
    for row in history:
        d = row["disease"].lower()
        if "healthy" in d:
            type_counts["Healthy"] += 1
        elif "blight" in d or "mold" in d or "rust" in d or "scab" in d:
            type_counts["Fungal"] += 1
        elif "bacterial" in d or "spot" in d:
            type_counts["Bacterial"] += 1
        elif "virus" in d or "mosaic" in d or "curl" in d:
            type_counts["Viral"] += 1
        elif "mite" in d or "pest" in d:
            type_counts["Pest"] += 1
        else:
            type_counts["Other"] += 1

    # Scans by day (last 14)
    day_counts: Counter[str] = Counter()
    for row in history:
        try:
            dt = datetime.fromisoformat(row["created_at"])
            day_counts[dt.strftime("%d %b")] += 1
        except (ValueError, TypeError):
            day_counts[row.get("date", "Unknown")[:6]] += 1

    recent_days = sorted(day_counts.items(), key=lambda x: x[0])[-14:]
    conf_trend = [row["conf"] for row in reversed(history[:20])]

    return {
        "empty": False,
        "total": len(history),
        "crop_counts": dict(crop_counts.most_common(8)),
        "disease_counts": dict(disease_counts.most_common(8)),
        "severity_counts": dict(severity_counts),
        "type_counts": dict(type_counts),
        "day_labels": [d[0] for d in recent_days],
        "day_values": [d[1] for d in recent_days],
        "conf_trend": conf_trend,
        "avg_conf": sum(row["conf"] for row in history) / len(history),
        "healthy_pct": sum(
            1 for row in history if "healthy" in row["disease"].lower()
        )
        / len(history)
        * 100,
    }
