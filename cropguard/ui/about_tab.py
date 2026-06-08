"""About project tab."""

from __future__ import annotations

import streamlit as st

from cropguard.config import APP_VERSION, MODEL_ACCURACY


def render_about_tab() -> None:
    st.markdown("### ℹ️ About This Project")
    c1, c2 = st.columns(2, gap="large")

    with c1:
        st.markdown(
            """
            #### 🎯 Project Title
            **Intelligent Crop Disease Detection and Management
            System using Deep Learning**

            #### 📌 Problem Statement
            Farmers in India lose 30–35% of crop yield annually due
            to plant diseases. Early detection is rare in rural areas.
            This system delivers instant AI-powered diagnosis with
            actionable treatment recommendations.

            #### 🔧 Technology Stack
            | Component | Tool |
            |---|---|
            | Model | EfficientNetB0 (Transfer Learning) |
            | Dataset | PlantVillage (87 000+ images) |
            | UI | Streamlit |
            | Weather | OpenWeatherMap API |
            | Storage | SQLite |
            | Reports | FPDF2 |
            """
        )

    with c2:
        st.markdown("#### 📊 Model Comparison")
        for name, acc, params, best in [
            ("CNN Baseline", 85.20, "8.2M", False),
            ("VGG16", 93.56, "14.8M", False),
            ("EfficientNetB3", 96.49, "11.2M", False),
            (f"EfficientNetB0 ⭐", MODEL_ACCURACY, "4.0M", True),
        ]:
            color = "#10b981" if best else "#6b7280"
            width = int((acc - 80) * 5)
            st.markdown(
                f"""
                <div class="medicine-item" style="border-color:{color}33;">
                  <div style="display:flex;justify-content:space-between;">
                    <span class="medicine-name" style="color:{color};">{name}</span>
                    <span style="color:white;font-weight:700;">{acc}%</span>
                  </div>
                  <div class="conf-bar-bg" style="margin-top:0.5rem;">
                    <div class="conf-bar-fg"
                         style="width:{width}%;
                           background:linear-gradient(90deg,{color},{color}99);">
                    </div>
                  </div>
                  <div class="medicine-detail">Parameters: {params}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("---")
    features = [
        ("🔍 AI Detection", f"{MODEL_ACCURACY}% accuracy, 38 classes"),
        ("📸 Photo Quality", "Pre-scan blur & lighting analysis"),
        ("⚡ Urgency Score", "Priority based on severity + weather"),
        ("📅 Treatment Plan", "Auto-generated 7-day action schedule"),
        ("💰 Cost Estimator", "Rough ₹/acre spray budget"),
        ("📊 Farm Dashboard", "Charts from your scan history"),
        ("⚖️ Compare Diseases", "Side-by-side symptom comparison"),
        ("📄 JSON + PDF", "Full reports for records & sharing"),
        ("🌦️ Weather Alerts", "Real-time spread risk warnings"),
        ("👍 Feedback Loop", "Continuous improvement from farmers"),
    ]
    cols = st.columns(2)
    for index, (title, detail) in enumerate(features):
        with cols[index % 2]:
            st.markdown(
                f"""
                <div class="medicine-item">
                  <div class="medicine-name">{title}</div>
                  <div class="medicine-detail">{detail}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        f"""
        <div class="footer">
          CropGuard AI v{APP_VERSION} &nbsp;·&nbsp;
          VI Sem B.Tech Computer Science &amp; Engineering &nbsp;·&nbsp;
          Mini Project 2025-26
        </div>
        """,
        unsafe_allow_html=True,
    )
