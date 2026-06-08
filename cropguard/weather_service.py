"""OpenWeatherMap integration."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any

import requests
import streamlit as st

from cropguard.config import WEATHER_TIMEOUT_SEC
from cropguard.utils import sanitize_city

logger = logging.getLogger(__name__)

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


@dataclass(frozen=True)
class WeatherData:
    temp: float
    humidity: int
    description: str
    city: str


@st.cache_data(ttl=900)
def fetch_weather(city: str, api_key: str) -> WeatherData | None:
    if not api_key:
        return None

    clean_city = sanitize_city(city)
    if not clean_city:
        return None

    try:
        response = requests.get(
            WEATHER_URL,
            params={"q": clean_city, "appid": api_key, "units": "metric"},
            timeout=WEATHER_TIMEOUT_SEC,
        )
        response.raise_for_status()
        payload: dict[str, Any] = response.json()
    except requests.RequestException as exc:
        logger.warning("Weather request failed for %s: %s", clean_city, exc)
        return None

    if payload.get("cod") != 200:
        return None

    main = payload.get("main", {})
    weather = (payload.get("weather") or [{}])[0]
    return WeatherData(
        temp=round(float(main.get("temp", 0)), 1),
        humidity=int(main.get("humidity", 0)),
        description=str(weather.get("description", "")).title(),
        city=str(payload.get("name", clean_city)),
    )


def weather_alerts(weather: WeatherData, disease_type: str) -> list[str]:
    alerts: list[str] = []
    h, t = weather.humidity, weather.temp

    if disease_type == "Fungal":
        if h > 70:
            alerts.append(
                f"High humidity ({h}%) — fungal spread risk is elevated. "
                "Consider spraying within 24 hours."
            )
        if t < 25:
            alerts.append(
                f"Cool temperature ({t}°C) favors fungal growth. Inspect crops daily."
            )
    elif disease_type == "Bacterial" and h > 60 and t > 25:
        alerts.append(
            f"Warm and humid ({t}°C / {h}%) — bacterial spread risk is elevated."
        )
    elif disease_type == "Pest" and h < 40:
        alerts.append(f"Low humidity ({h}%) — spider mite outbreaks are more likely.")
    elif disease_type == "Viral" and t > 28:
        alerts.append(
            f"Hot weather ({t}°C) — insect vector activity may increase virus spread."
        )

    return alerts
