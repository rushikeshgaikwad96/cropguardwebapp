"""Pre-analysis image quality checks (inspired by Plantix / Agrio photo guides)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from PIL import Image


@dataclass(frozen=True)
class ImageQualityReport:
    score: int
    brightness_label: str
    sharpness_label: str
    resolution_ok: bool
    tips: tuple[str, ...]
    ready_for_ai: bool


def _brightness_label(mean: float) -> str:
    if mean < 55:
        return "Too dark"
    if mean > 200:
        return "Overexposed"
    return "Good"


def _sharpness_label(variance: float) -> str:
    if variance < 80:
        return "Blurry"
    if variance < 150:
        return "Slightly soft"
    return "Sharp"


def analyze_image_quality(image: Image.Image) -> ImageQualityReport:
    w, h = image.size
    resolution_ok = w >= 200 and h >= 200

    # Downscale for performance if dimensions are large (> 800px) to prevent main thread freezes
    max_dim = 800
    if w > max_dim or h > max_dim:
        scale = max_dim / max(w, h)
        resized_img = image.resize((int(w * scale), int(h * scale)), Image.Resampling.BILINEAR)
    else:
        resized_img = image

    rgb = resized_img.convert("RGB")
    gray = np.array(rgb.convert("L"), dtype=np.float32)
    mean_brightness = float(gray.mean())

    # Laplacian variance — common blur proxy
    laplacian = (
        -4 * gray[1:-1, 1:-1]
        + gray[:-2, 1:-1]
        + gray[2:, 1:-1]
        + gray[1:-1, :-2]
        + gray[1:-1, 2:]
    )
    sharpness_var = float(np.var(laplacian))

    brightness = _brightness_label(mean_brightness)
    sharpness = _sharpness_label(sharpness_var)

    score = 100
    tips: list[str] = []

    if brightness == "Too dark":
        score -= 25
        tips.append("Move to brighter daylight or use flash off-camera.")
    elif brightness == "Overexposed":
        score -= 20
        tips.append("Avoid direct harsh sun — use diffused light or shade.")

    if sharpness == "Blurry":
        score -= 35
        tips.append("Hold the phone steady and tap to focus on the leaf.")
    elif sharpness == "Slightly soft":
        score -= 12
        tips.append("Move closer and keep the camera still for a sharper shot.")

    if not resolution_ok:
        score -= 20
        tips.append("Use a closer photo — leaf should fill most of the frame.")

    if w > h * 2 or h > w * 2:
        score -= 8
        tips.append("Crop tightly around one leaf for best accuracy.")

    if not tips:
        tips.append("Image quality looks good — ready for AI analysis.")

    score = max(0, min(100, score))
    ready = score >= 55 and sharpness != "Blurry"

    return ImageQualityReport(
        score=score,
        brightness_label=brightness,
        sharpness_label=sharpness,
        resolution_ok=resolution_ok,
        tips=tuple(tips),
        ready_for_ai=ready,
    )
