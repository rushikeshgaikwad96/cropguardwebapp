"""Class names and disease knowledge base loading."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import streamlit as st

logger = logging.getLogger(__name__)

_FALLBACK_CLASSES = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry_(including_sour)___Powdery_mildew",
    "Cherry_(including_sour)___healthy",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
    "Corn_(maize)___Common_rust_",
    "Corn_(maize)___Northern_Leaf_Blight",
    "Corn_(maize)___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]


def _first_existing(app_dir: Path, relative_paths: tuple[str, ...]) -> Path | None:
    for rel in relative_paths:
        path = app_dir / rel
        if path.is_file():
            return path
    return None


@st.cache_data(show_spinner=False)
def load_class_names(_app_dir: str, _paths: tuple[str, ...]) -> list[str]:
    app_dir = Path(_app_dir)
    path = _first_existing(app_dir, _paths)
    if path:
        with path.open(encoding="utf-8") as fp:
            data = json.load(fp)
        if isinstance(data, list) and data:
            return data
        logger.warning("Class names file empty: %s", path)
    logger.warning("Using built-in class name fallback list")
    return _FALLBACK_CLASSES.copy()


@st.cache_data(show_spinner=False)
def load_knowledge_base(_app_dir: str, _paths: tuple[str, ...]) -> dict[str, Any]:
    app_dir = Path(_app_dir)
    path = _first_existing(app_dir, _paths)
    if path:
        with path.open(encoding="utf-8") as fp:
            data = json.load(fp)
        if isinstance(data, dict):
            return data
        logger.warning("Knowledge base invalid format: %s", path)
    logger.warning("Knowledge base not found — recommendations will be limited")
    return {}


def lookup_disease(kb: dict[str, Any], class_key: str) -> dict[str, Any]:
    if class_key in kb:
        return dict(kb[class_key])

    lower = class_key.lower()
    for key, value in kb.items():
        if key.lower() == lower:
            return dict(value)

    for key, value in kb.items():
        kl, vl = key.lower(), lower
        if kl in vl or vl in kl:
            return dict(value)

    return {}
