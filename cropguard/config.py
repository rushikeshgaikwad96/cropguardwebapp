"""Application configuration from environment variables and Streamlit secrets."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent.parent
APP_VERSION = "4.0.0"
MODEL_ACCURACY = 97.75
NUM_CLASSES = 38
IMG_SIZE = 224
CONFIDENCE_WARN_THRESHOLD = 55.0
CONFIDENCE_LOW_THRESHOLD = 40.0
MAX_UPLOAD_MB = 12
HISTORY_LIMIT = 50
WEATHER_TIMEOUT_SEC = 8


@dataclass(frozen=True)
class Settings:
    app_dir: Path
    db_path: Path
    openweather_api_key: str
    model_b0_paths: tuple[str, ...]
    model_b3_paths: tuple[str, ...]
    class_names_paths: tuple[str, ...]
    knowledge_base_paths: tuple[str, ...]


def _secret_or_env(key: str, env_var: str) -> str:
    try:
        value = st.secrets.get(key, "")
        if value:
            return str(value).strip()
    except (FileNotFoundError, KeyError, AttributeError, TypeError):
        pass
    nested = os.environ.get(env_var, "").strip()
    if nested:
        return nested
    try:
        ow = st.secrets.get("openweather", {})
        if isinstance(ow, dict):
            return str(ow.get("api_key", "")).strip()
    except (FileNotFoundError, KeyError, AttributeError, TypeError):
        pass
    return ""


def get_settings() -> Settings:
    return Settings(
        app_dir=APP_DIR,
        db_path=APP_DIR / "data" / "cropguard.db",
        openweather_api_key=_secret_or_env("OPENWEATHER_API_KEY", "OPENWEATHER_API_KEY"),
        model_b0_paths=(
            "cropguard_model.tflite",
            "efficientnet_best.keras",
            "week2_output/efficientnet_best.keras",
        ),
        model_b3_paths=(
            "week3_output/EfficientNetB3_best.keras",
            "EfficientNetB3_best.keras",
        ),
        class_names_paths=(
            "class_names.json",
            "knowledge_base/class_names.json",
            "week2_output/class_names.json",
        ),
        knowledge_base_paths=(
            "disease_knowledge_base.json",
            "knowledge_base/disease_knowledge_base.json",
        ),
    )
