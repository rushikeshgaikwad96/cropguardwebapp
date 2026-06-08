"""Rich advisory UI blocks shown after detection. Inspired by Plantix and Agrio dashboards."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import streamlit as st

from cropguard.advisor import (
    build_treatment_plan,
    compute_urgency,
    estimate_treatment_cost,
    find_similar_diseases,
    seasonal_tips,
)
from cropguard.database import save_feedback
from cropguard.image_quality import ImageQualityReport
from cropguard.localization import t, translate_term
from cropguard.utils import escape_html
from cropguard.weather_service import WeatherData


def render_image_quality_panel(report: ImageQualityReport, lang: str = "en") -> None:
    color = "#10b981" if report.score >= 70 else "#f59e0b" if report.score >= 50 else "#ef4444"
    st.markdown(
        f"""
        <div class="quality-card" style="border-color:{color}55;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="color:var(--text-muted);font-size:0.78rem;text-transform:uppercase;font-weight:600;">
                {escape_html(t("photo_quality", lang))}</div>
              <div style="font-size:2rem;font-weight:800;color:{color};">{report.score}/100</div>
            </div>
            <div style="text-align:right;font-size:0.85rem;color:var(--text-color);line-height:1.4;">
              Brightness: {escape_html(report.brightness_label)}<br>
              Sharpness: {escape_html(report.sharpness_label)}<br>
              Resolution: {"OK" if report.resolution_ok else "Low"}
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    for tip in report.tips:
        st.caption(f"• {tip}")
    if not report.ready_for_ai:
        st.warning(t("photo_poor_warn", lang))


def render_urgency_panel(
    *,
    healthy: bool,
    severity: str,
    confidence: float,
    disease_type: str,
    weather: WeatherData | None,
    lang: str = "en"
) -> None:
    if healthy:
        return
    label_key, score, color = compute_urgency(
        healthy=healthy,
        severity=severity,
        confidence=confidence,
        disease_type=disease_type,
        weather=weather,
    )
    
    # Translate label
    # label_key is either action_urgent, action_moderate or action_monitor
    label_text = t(label_key, lang)
    if label_key == "action_urgent":
        label_text = "🚨 " + ("त्वरित कार्रवाई — २४-४८ तासांत फवारणी करा" if lang == "mr" else "त्वरित कार्रवाई — २४-४८ घंटे में छिड़काव करें" if lang == "hi" else "Urgent — act within 24–48 hrs")
    elif label_key == "action_moderate":
        label_text = "⚠️ " + ("मध्यम — या आठवड्यात उपचार करा" if lang == "mr" else "सामान्य — इस सप्ताह उपचार करें" if lang == "hi" else "Moderate — treat this week")
    elif label_key == "action_monitor":
        label_text = "🔍 " + ("नियमित निरीक्षण करा" if lang == "mr" else "नियमित निगरानी करें" if lang == "hi" else "Monitor — confirm symptoms first")

    st.markdown(
        f"""
        <div class="urgency-card" style="border-left:4px solid {color};">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div>
              <div style="color:var(--text-muted);font-size:0.78rem;text-transform:uppercase;font-weight:600;">
                {escape_html(t("action_priority", lang))}</div>
              <div style="color:{color};font-size:1.15rem;font-weight:700;">{escape_html(label_text)}</div>
            </div>
            <div style="font-size:1.8rem;font-weight:800;color:{color};">{score}</div>
          </div>
          <div class="conf-bar-bg" style="margin-top:0.6rem;">
            <div class="conf-bar-fg" style="width:{score}%;background:{color};"></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_treatment_plan_panel(info: dict[str, Any], confidence: float, lang: str = "en") -> None:
    # Plantix prescriptive tabs
    tab_chem, tab_org, tab_prev = st.tabs(
        [
            t("chemical_tab", lang),
            t("organic_tab", lang),
            t("prevention_tab", lang)
        ]
    )

    with tab_chem:
        medicines = info.get("medicines") or []
        chemical_meds = [m for m in medicines if m.get("name") != "No chemical cure available"]
        if not chemical_meds:
            st.info("No chemical cure listed in regional database.")
        else:
            for med in chemical_meds:
                st.markdown(
                    f"""
                    <div class="medicine-item">
                      <div class="medicine-name">🧪 {escape_html(med.get('name', ''))}</div>
                      <div class="medicine-detail">
                        <b>Dose:</b> {escape_html(med.get('dose', ''))} | 
                        <b>Frequency:</b> {escape_html(med.get('frequency', ''))}
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            if info.get("best_spray_time"):
                st.caption(f"⏱️ **Best Spraying Schedule:** {escape_html(info.get('best_spray_time'))}")

    with tab_org:
        org_alternatives = info.get("organic_alternatives") or []
        if not org_alternatives:
            st.info("No specific biological treatments found. Maintain plant hygiene.")
        else:
            for item in org_alternatives:
                st.markdown(
                    f"""
                    <div class="green-item">
                      🌿 {escape_html(item)}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    with tab_prev:
        prevention = info.get("prevention") or []
        if not prevention:
            st.info("Monitor crop weekly for water logging or pests.")
        else:
            for index, step in enumerate(prevention, 1):
                st.markdown(
                    f"""
                    <div class="prev-item">
                      <span class="prev-num">{index}</span>
                      <span class="prev-action">{escape_html(step)}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_cost_panel(medicines: list[dict[str, Any]], lang: str = "en") -> None:
    c1, c2 = st.columns(2)
    with c1:
        unit = st.selectbox(
            "Land Unit" if lang == "en" else "जमीन मोजमाप एकक" if lang == "mr" else "भूमि मापन इकाई",
            ["Acres", "Hectares", "Gunthas", "Bighas"],
            key="cost_unit_selector"
        )
    with c2:
        strategy = st.selectbox(
            "Strategy" if lang == "en" else "उपचार धोरण" if lang == "mr" else "उपचार रणनीति",
            ["balanced", "organic_only", "chemical_only"],
            format_func=lambda x: "Chemical + Organic" if x == "balanced" else "Pure Organic" if x == "organic_only" else "Chemical Only",
            key="cost_strategy_selector"
        )

    # Label dictionary for translation
    area_labels = {
        "Acres": ("Field size (acres)", "खेत का आकार (एकड़)", "शेत आकारमान (एकर)"),
        "Hectares": ("Field size (hectares)", "खेत का आकार (हेक्टेयर)", "शेत आकारमान (हेक्टर)"),
        "Gunthas": ("Field size (gunthas)", "खेत का आकार (गुंठे)", "शेत आकारमान (गुंठे)"),
        "Bighas": ("Field size (bighas)", "खेत का आकार (बीघा)", "शेत आकारमान (बिघे)")
    }
    
    label_tuple = area_labels.get(unit, area_labels["Acres"])
    slider_label = label_tuple[2] if lang == "mr" else label_tuple[1] if lang == "hi" else label_tuple[0]

    # Render Slider
    max_val = 100.0 if unit == "Gunthas" else 10.0
    step_val = 1.0 if unit == "Gunthas" else 0.5
    start_val = 10.0 if unit == "Gunthas" else 1.0

    acres = st.slider(slider_label, 0.5, max_val, start_val, step_val, key="cost_acres_slider")
    cost = estimate_treatment_cost(medicines, acres, unit, strategy)

    if cost["total_inr"] <= 0:
        st.info(cost["note"])
        return

    # Draw beautiful styled cost card with native bar chart
    cost_title = t("cost_per_cycle", lang)
    st.markdown(
        f"""
        <div style="background:var(--card-bg);border:1px solid var(--card-border);border-radius:12px;padding:1rem;margin-bottom:1rem;">
          <div style="color:var(--text-muted);font-size:0.8rem;text-transform:uppercase;font-weight:600;">{escape_html(cost_title)}</div>
          <div style="font-size:1.8rem;font-weight:800;color:var(--primary-color);">₹{cost['total_inr']:,.0f} <span style="font-size:0.9rem;font-weight:400;color:var(--text-muted);">/ spray cycle</span></div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Render list with translated indicators
    for item in cost["items"]:
        st.caption(f"• {item['name']}: ~₹{item['estimate_inr']:,.0f}")
        
    # Cost breakdown chart
    chart_data = {
        "Remedy": [item["name"] for item in cost["items"]],
        "Cost (₹)": [item["estimate_inr"] for item in cost["items"]]
    }
    st.bar_chart(data=chart_data, x="Remedy", y="Cost (₹)", color=THEME_PALETTES.get(st.session_state.get("theme", "Emerald Forest"), {}).get("dark", {}).get("primary_color", "#10b981"))
    st.caption(cost["note"])


def render_seasonal_panel(crop: str, lang: str = "en") -> None:
    tips = seasonal_tips(crop)
    with st.expander("🌦 Seasonal Advisory" if lang == "en" else "🌦 हंगामी पीक सल्ला" if lang == "mr" else "🌦 मौसमी कृषि सलाह", expanded=False):
        for tip in tips:
            st.markdown(f"- {tip}")


def render_similar_diseases_panel(
    class_key: str,
    kb: dict[str, Any],
    results: list[dict[str, Any]],
    lang: str = "en"
) -> None:
    similar = find_similar_diseases(class_key, kb, results)
    if not similar:
        return
    with st.expander(t("similar_diseases", lang), expanded=False):
        for item in similar:
            conf = (
                f" — {item['confidence']:.1f}%"
                if item.get("confidence") is not None
                else ""
            )
            disease_type_translated = translate_term(item["type"], lang)
            st.markdown(f"**{item['name']}** ({disease_type_translated}){conf}")


def render_feedback_panel(db_path: Path, scan_id: int | None, lang: str = "en") -> None:
    st.markdown(f"**{t('feedback_title', lang)}**")
    c1, c2 = st.columns(2)
    with c1:
        if st.button(t("fb_yes", lang), use_container_width=True, key="fb_yes"):
            save_feedback(db_path, scan_id=scan_id, helpful=True)
            st.success(t("fb_thanks", lang))
    with c2:
        if st.button(t("fb_no", lang), use_container_width=True, key="fb_no"):
            save_feedback(db_path, scan_id=scan_id, helpful=False)
            st.info(t("fb_try_again", lang))


# Theme Definition Copy to ensure local bar charts match primary color accent perfectly
THEME_PALETTES: dict[str, dict[str, dict[str, str]]] = {
    "Emerald Forest": {"dark": {"primary_color": "#10b981"}},
    "Midnight Gold": {"dark": {"primary_color": "#fbbf24"}},
    "Oceanic Blue": {"dark": {"primary_color": "#3b82f6"}}
}
