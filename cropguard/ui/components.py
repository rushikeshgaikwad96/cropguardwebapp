"""Reusable UI building blocks styled using theme variables for perfect Light/Dark mode contrast."""

from __future__ import annotations

from typing import Any

import streamlit as st

from cropguard.config import MODEL_ACCURACY, NUM_CLASSES
from cropguard.utils import escape_html, format_class_label


def render_hero() -> None:
    """Plantix-styled thin, flat top-bar for saving vertical fold space."""
    st.markdown(
        f"""
        <div class="hero-banner">
          <div class="hero-title">🌿 CropGuard AI</div>
          <div class="hero-sub">Intelligent Crop Disease Detection &amp; Management System</div>
          <div class="hero-badge">
            EfficientNetB0 &nbsp;·&nbsp; {MODEL_ACCURACY}% Accuracy &nbsp;·&nbsp;
            {NUM_CLASSES} Disease Classes &nbsp;·&nbsp; PlantVillage Dataset
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(value: str, label: str) -> None:
    """Standard dashboard flat KPI card."""
    st.markdown(
        f"""
        <div class="metric-card">
          <div class="metric-value">{escape_html(value)}</div>
          <div class="metric-label">{escape_html(label)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_weather_card(weather: Any) -> None:
    """Weather widget using theme variables to preserve contrast in light/dark modes."""
    st.markdown(
        f"""
        <div class="weather-card">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="color:var(--text-muted);font-size:0.75rem;
                   text-transform:uppercase;letter-spacing:1px;font-weight:600;">Weather / हवामान</div>
              <div style="color:var(--text-color);font-size:1.15rem;font-weight:700;">
                {escape_html(weather.city)}</div>
              <div style="color:var(--text-muted);font-size:0.85rem;">
                {escape_html(weather.description)}</div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:1.8rem;font-weight:800;color:var(--primary-color);">
                {weather.temp}°C</div>
              <div style="color:var(--text-muted);font-size:0.85rem;font-weight:500;">💧 {weather.humidity}%</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_result_header(
    *,
    healthy: bool,
    display_name: str,
    crop: str,
    dtype: str,
    severity: str,
    confidence: float,
    cause: str,
) -> None:
    """Diagnosed result header card with high-contrast theme tags."""
    border = "#10b981" if healthy else "#ef4444"
    badge = (
        '<span class="badge-healthy">✅ HEALTHY PLANT / निरोगी वनस्पती</span>'
        if healthy
        else '<span class="badge-disease">⚠️ DISEASE DETECTED / बाधित वनस्पती</span>'
    )
    st.markdown(
        f"""
        <div class="result-card" style="border-left:5px solid {border};">
          {badge}
          <div class="disease-name">{escape_html(display_name)}</div>
          <div style="margin:0.4rem 0 0.8rem 0;">
            <span class="info-chip">🌱 {escape_html(crop)}</span>
            <span class="info-chip">🦠 {escape_html(dtype)}</span>
            <span class="info-chip">⚠️ {escape_html(severity)}</span>
          </div>
          <div style="margin-top:0.8rem;padding-top:0.8rem;border-top:1px solid var(--card-border);">
            <div style="color:var(--text-muted);font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;font-weight:600;">Confidence / विश्वासार्हता</div>
            <div style="color:var(--text-color);font-size:1.8rem;font-weight:800;margin-top:0.1rem;">
              {confidence:.1f}%</div>
            <div class="conf-bar-bg">
              <div class="conf-bar-fg" style="width:{min(confidence, 100):.1f}%;"></div>
            </div>
          </div>
          <div style="margin-top:0.6rem;color:var(--text-muted);font-size:0.85rem;">
            <b>Cause / कारण:</b> <span style="color:var(--text-color);">{escape_html(cause)}</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_disease_details(info: dict[str, Any]) -> None:
    """Renders tabular remedies and prevention actions from the knowledge base."""
    if info.get("symptoms"):
        st.markdown('<div class="section-title">🔬 Symptoms / लक्षणे</div>', unsafe_allow_html=True)
        for symptom in info["symptoms"]:
            st.markdown(
                f'<div class="green-item">• {escape_html(symptom)}</div>',
                unsafe_allow_html=True,
            )

    if info.get("medicines"):
        st.markdown('<div class="section-title">💊 Medicines / औषधे</div>', unsafe_allow_html=True)
        for med in info["medicines"]:
            if med.get("name") == "No chemical cure available":
                continue
            st.markdown(
                f"""
                <div class="medicine-item">
                  <div class="medicine-name">🧪 {escape_html(med['name'])}
                    <span style="font-size:0.75rem;color:var(--text-muted);font-weight:400;">
                      ({escape_html(med.get('type', ''))})
                    </span>
                  </div>
                  <div class="medicine-detail">
                    📏 {escape_html(med.get('dose', ''))} &nbsp;|&nbsp;
                    🔄 {escape_html(med.get('frequency', ''))}
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    if info.get("organic_alternatives"):
        st.markdown(
            '<div class="section-title">🌿 Organic Alternatives / सेंद्रिय पर्याय</div>',
            unsafe_allow_html=True,
        )
        for item in info["organic_alternatives"]:
            st.markdown(
                f'<div class="green-item">🍃 {escape_html(item)}</div>',
                unsafe_allow_html=True,
            )

    if info.get("prevention"):
        st.markdown('<div class="section-title">🛡️ Prevention / प्रतिबंधात्मक उपाय</div>', unsafe_allow_html=True)
        for index, step in enumerate(info["prevention"], 1):
            st.markdown(
                f"""
                <div class="prev-item">
                  <div class="prev-num">{index}</div>
                  <div>{escape_html(step)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    if info.get("best_spray_time"):
        st.markdown(
            f'<div class="green-item" style="border-color:var(--primary-color);font-weight:600;">⏰ Best Spray Time / फवारणीची योग्य वेळ: {escape_html(info["best_spray_time"])}</div>',
            unsafe_allow_html=True,
        )

    if info.get("do_not"):
        st.markdown('<div class="section-title">❌ Do NOT / काय करू नये</div>', unsafe_allow_html=True)
        for item in info["do_not"]:
            st.markdown(
                f'<div class="red-item">🚫 {escape_html(item)}</div>',
                unsafe_allow_html=True,
            )


def display_name_for(class_key: str, info: dict[str, Any]) -> str:
    return info.get("common_name") or format_class_label(class_key)
