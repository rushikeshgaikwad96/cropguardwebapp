"""Smart advisory engine — pathogen risk indexing, treatment plans, seasonal tips, cost estimates."""

from __future__ import annotations

from calendar import month_name
from datetime import datetime
from typing import Any

from cropguard.utils import is_healthy
from cropguard.weather_service import WeatherData

SEVERITY_WEIGHT = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
MONTHLY_CROP_TIPS: dict[str, dict[int, list[str]]] = {
    "Tomato": {
        3: ["Start nursery beds; watch for damping-off in humid trays."],
        6: ["Peak early blight risk — scout lower leaves twice weekly."],
        9: ["Reduce nitrogen; focus on fruit ripening and leaf mold control."],
    },
    "Potato": {
        4: ["Plant certified seed; apply preventive fungicide before canopy closes."],
        7: ["Late blight alert season — ensure field drainage and airflow."],
        10: ["Harvest window — destroy infected vines before storage."],
    },
    "Corn (maize)": {
        5: ["Northern leaf blight favors wet canopy — avoid dense planting."],
        7: ["Scout for rust and gray leaf spot during grain fill."],
        8: ["Monitor common rust after warm humid spells."],
    },
    "Grape": {
        4: ["Powdery mildew begins in spring — sulfur or fungicide at bud break."],
        7: ["Black rot risk rises with rain — remove infected berries early."],
        9: ["Pre-harvest interval — follow label PHI strictly."],
    },
    "Apple": {
        3: ["Scab primary infection period — spray before rain at green tip."],
        5: ["Fire blight watch on blossoms during warm wet weather."],
        9: ["Harvest disease management — avoid bruising healthy fruit."],
    },
}


def compute_urgency(
    *,
    healthy: bool,
    severity: str,
    confidence: float,
    disease_type: str,
    weather: WeatherData | None,
) -> tuple[str, int, str]:
    """Returns (label_key, score 0-100, color hex). Uses Pathogen Risk Index (PRI) model."""
    if healthy:
        return "healthy_msg", 5, "#10b981"

    base = SEVERITY_WEIGHT.get(severity, 2) * 18
    conf_factor = max(0, (confidence - 40) / 60) * 25
    score = int(min(100, base + conf_factor))

    # Pathogen Propagation Index (PPI) calculations
    if weather:
        h, t = weather.humidity, weather.temp
        # Fungal Sporulation favorable conditions: Warm and highly humid
        if disease_type == "Fungal":
            if h > 70:
                score = min(100, score + 15)
            if 15 <= t <= 26:
                score = min(100, score + 10)
        # Bacterial blight favors high humidity + high heat
        elif disease_type == "Bacterial":
            if h > 60 and t > 25:
                score = min(100, score + 16)
        # Pest outbreaks multiply faster in dry hot conditions
        elif disease_type == "Pest":
            if h < 40 and t > 28:
                score = min(100, score + 14)
        # Viral replication and insect vector activity increases in extreme heat
        elif disease_type == "Viral":
            if t > 28:
                score = min(100, score + 12)

    if score >= 75:
        return "action_urgent", score, "#ef4444"
    if score >= 50:
        return "action_moderate", score, "#f59e0b"
    return "action_monitor", score, "#3b82f6"


def build_treatment_plan(info: dict[str, Any], confidence: float) -> list[dict[str, str]]:
    """7-day action plan synthesized from knowledge base."""
    if not info or is_healthy(str(info.get("common_name", ""))):
        return [
            {"day": "Daily", "action": "Monitor plants; maintain balanced irrigation and nutrition."},
        ]

    medicines = [
        m for m in (info.get("medicines") or [])
        if m.get("name") != "No chemical cure available"
    ]
    primary = medicines[0] if medicines else None
    organic = (info.get("organic_alternatives") or [])[:1]
    prevention = info.get("prevention") or []

    plan: list[dict[str, str]] = [
        {
            "day": "Day 1",
            "action": "Confirm diagnosis in field; remove heavily infected leaves and destroy away from field.",
        },
        {
            "day": "Day 1",
            "action": f"Photograph affected area for records (model confidence {confidence:.0f}%).",
        },
    ]

    if primary:
        plan.append(
            {
                "day": "Day 1–2",
                "action": (
                    f"Apply {primary['name']} — {primary.get('dose', 'as labeled')}, "
                    f"{primary.get('frequency', 'per label')}. "
                    f"{info.get('best_spray_time', 'Spray early morning or evening.')}"
                ),
            }
        )

    if organic:
        plan.append(
            {"day": "Day 3", "action": f"Organic follow-up: {organic[0]}."}
        )

    plan.append(
        {
            "day": "Day 4–5",
            "action": "Re-scout same plants; check if spots are spreading to new leaves.",
        }
    )

    if len(medicines) > 1:
        plan.append(
            {
                "day": "Day 7",
                "action": f"Repeat spray if label allows — alternate: {medicines[1]['name']}.",
            }
        )
    else:
        plan.append(
            {"day": "Day 7", "action": "Repeat preventive spray per product label if weather stays favorable for disease."}
        )

    if prevention:
        plan.append(
            {"day": "Ongoing", "action": f"Prevention: {prevention[0]}"}
        )

    return plan


def seasonal_tips(crop: str, month: int | None = None) -> list[str]:
    month = month or datetime.now().month
    tips: list[str] = []

    for crop_key, monthly in MONTHLY_CROP_TIPS.items():
        if crop_key.lower() in crop.lower() or crop.lower() in crop_key.lower():
            if month in monthly:
                tips.extend(monthly[month])
            break

    if not tips:
        tips.append(
            f"{month_name[month]}: Scout fields weekly; remove infected plant debris after rains."
        )

    if month in (6, 7, 8, 9):
        tips.append("Monsoon season — improve drainage and avoid evening overhead irrigation.")
    elif month in (3, 4, 5):
        tips.append("Pre-monsoon: strengthen plants with balanced nutrition before disease pressure rises.")

    return tips


def estimate_treatment_cost(
    medicines: list[dict[str, Any]],
    area: float = 1.0,
    unit: str = "Acres",
    strategy: str = "balanced"
) -> dict[str, Any]:
    """Estimated INR cost with regional unit conversions and strategy selections."""
    if not medicines:
        return {"total_inr": 0, "items": [], "note": "No chemical treatment listed — use organic options."}

    # Area conversion to baseline Acres
    # 1 Hectare = 2.47 Acres
    # 1 Guntha = 0.025 Acres
    # 1 Bigha = 0.62 Acres
    conversion_factors = {
        "Acres": 1.0,
        "Hectares": 2.47,
        "Gunthas": 0.025,
        "Bighas": 0.62
    }
    factor = conversion_factors.get(unit, 1.0)
    acres = area * factor

    # Strategy cost adjustments
    strategy_factors = {
        "balanced": 1.0,
        "organic_only": 0.7,
        "chemical_only": 0.9
    }
    strat_factor = strategy_factors.get(strategy, 1.0)

    unit_costs = {
        "mancozeb": 180,
        "captan": 220,
        "copper": 350,
        "neem": 120,
        "sulfur": 90,
        "thiophanate": 280,
        "myclobutanil": 320,
    }
    items: list[dict[str, Any]] = []
    total = 0.0

    for med in medicines[:3]:
        name = str(med.get("name", "")).lower()
        unit_price = 200.0
        for key, price in unit_costs.items():
            if key in name:
                unit_price = float(price)
                break
        
        # Apply strategy modification
        line_price = round(unit_price * acres * strat_factor, 0)
        total += line_price
        items.append({"name": med["name"], "estimate_inr": line_price})

    return {
        "total_inr": round(total, 0),
        "items": items,
        "note": f"Indicative cost per {unit} per spray cycle. Strategy: {strategy}. Actual prices vary by brand and region.",
    }


def find_similar_diseases(
    class_key: str,
    kb: dict[str, Any],
    top_predictions: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Same crop or confusable diseases from top-k predictions."""
    info = kb.get(class_key, {})
    crop = info.get("crop", class_key.split("___")[0])
    similar: list[dict[str, Any]] = []
    seen = {class_key}

    for pred in top_predictions[1:]:
        key = pred["class"]
        if key in seen:
            continue
        seen.add(key)
        entry = kb.get(key, {})
        if entry.get("crop") == crop or crop.lower() in key.lower():
            similar.append(
                {
                    "class_key": key,
                    "name": entry.get("common_name", key),
                    "confidence": pred["conf"],
                    "type": entry.get("type", "?"),
                }
            )

    for key, entry in kb.items():
        if len(similar) >= 4:
            break
        if key in seen:
            continue
        if entry.get("crop") == crop and entry.get("type") == info.get("type"):
            similar.append(
                {
                    "class_key": key,
                    "name": entry.get("common_name", key),
                    "confidence": None,
                    "type": entry.get("type", "?"),
                }
            )
            seen.add(key)

    return similar[:4]
