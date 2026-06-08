"""TensorFlow model loading and inference."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import streamlit as st
from PIL import Image

from cropguard.config import IMG_SIZE, Settings

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class ModelLoadResult:
    model: Any | None
    source: str | None
    error: str | None


@dataclass(frozen=True)
class PredictionItem:
    class_name: str
    confidence: float


def _resolve_model_path(app_dir: Path, relative_paths: tuple[str, ...]) -> Path | None:
    for rel in relative_paths:
        path = app_dir / rel
        if path.is_file():
            return path
    return None


def _load_with_strategies(path: Path, model_type: str = "B0") -> Any:
    import tensorflow as tf

    if path.suffix == ".tflite":
        logger.info("Loading TFLite model path: %s", path)
        interpreter = tf.lite.Interpreter(model_path=str(path))
        interpreter.allocate_tensors()
        return interpreter

    compile_kwargs = dict(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )

    try:
        model = tf.keras.models.load_model(path, compile=False)
        model.compile(**compile_kwargs)
        return model
    except Exception as exc_a:
        logger.debug("Strategy A failed for %s: %s", path, exc_a)

    try:
        model = tf.keras.models.load_model(path, compile=False, safe_mode=False)
        model.compile(**compile_kwargs)
        return model
    except Exception as exc_b:
        logger.debug("Strategy B failed for %s: %s", path, exc_b)

    # Strategy C: Rebuild architecture and load weights
    from tensorflow.keras import layers, models as km
    from tensorflow.keras.applications import EfficientNetB0, EfficientNetB3

    if model_type == "B3":
        logger.info("Strategy C: Rebuilding EfficientNetB3 structure...")
        base = EfficientNetB3(weights=None, include_top=False, input_shape=(IMG_SIZE, IMG_SIZE, 3))
    else:
        logger.info("Strategy C: Rebuilding EfficientNetB0 structure...")
        base = EfficientNetB0(weights=None, include_top=False, input_shape=(IMG_SIZE, IMG_SIZE, 3))

    rebuilt = km.Sequential(
        [
            base,
            layers.GlobalAveragePooling2D(),
            layers.BatchNormalization(),
            layers.Dense(256, activation="relu"),
            layers.Dropout(0.5),
            layers.Dense(38, activation="softmax"),
        ]
    )
    rebuilt.load_weights(str(path))
    rebuilt.compile(**compile_kwargs)
    return rebuilt


@st.cache_resource(show_spinner="Loading AI model…")
def _load_model_cached(path_str: str, model_type: str) -> Any:
    path = Path(path_str)
    return _load_with_strategies(path, model_type)


def load_model(_app_dir: str, _paths: tuple[str, ...], model_type: str = "B0") -> ModelLoadResult:
    app_dir = Path(_app_dir)
    path = _resolve_model_path(app_dir, _paths)
    if path is None:
        return ModelLoadResult(
            model=None,
            source=None,
            error=(
                f"Model file not found. Ensure the required {model_type} Keras model is placed "
                "in the appropriate path and restart the application."
            ),
        )

    try:
        model = _load_model_cached(str(path), model_type)
        return ModelLoadResult(model=model, source=str(path.name), error=None)
    except Exception as exc:
        logger.exception("Model load failed for %s", path)
        return ModelLoadResult(
            model=None,
            source=None,
            error=f"Failed to load model from `{path.name}`: {exc}",
        )


def preprocess_image(image: Image.Image) -> np.ndarray:
    rgb = image.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    arr = np.array(rgb, dtype=np.float32)
    return np.expand_dims(arr, axis=0)


def predict(
    image: Image.Image,
    model: Any,
    class_names: list[str],
    top_k: int = 3,
) -> list[PredictionItem]:
    batch = preprocess_image(image)
    if hasattr(model, "allocate_tensors"):
        # TFLite interpreter
        input_details = model.get_input_details()
        output_details = model.get_output_details()
        model.set_tensor(input_details[0]['index'], batch)
        model.invoke()
        raw = model.get_tensor(output_details[0]['index'])[0]
    else:
        # Keras model
        raw = model(batch, training=False).numpy()[0]
    indices = np.argsort(raw)[::-1][:top_k]

    results: list[PredictionItem] = []
    for idx in indices:
        if 0 <= idx < len(class_names):
            results.append(
                PredictionItem(
                    class_name=class_names[int(idx)],
                    confidence=float(raw[idx]) * 100.0,
                )
            )
    return results
