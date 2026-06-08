"""Scan history tab. Localized for regional agricultural context."""

from __future__ import annotations

import streamlit as st

from cropguard.config import Settings
from cropguard.database import clear_history, export_history_csv, get_history, get_history_stats
from cropguard.localization import t, translate_crop, translate_disease_name, translate_term
from cropguard.ui.components import render_metric_card


def render_history_tab(settings: Settings, lang: str = "en") -> None:
    history = get_history(settings.db_path)
    stats = get_history_stats(settings.db_path)

    if not history:
        st.markdown(
            f"""
            <div style="text-align:center;padding:3.5rem;color:var(--text-muted);">
              <div style="font-size:3rem;opacity:0.25;">📋</div>
              <div style="margin-top:1rem;font-weight:700;font-size:1.15rem;">{escape_html(t("no_scans", lang))}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    # Translate labels
    c1, c2, c3, c4 = st.columns(4)
    labels = [
        "Total Scans" if lang == "en" else "एकूण स्कॅन" if lang == "mr" else "कुल स्कैन",
        "Diseases Found" if lang == "en" else "आढळलेले रोग" if lang == "mr" else "पाए गए रोग",
        "Healthy Plants" if lang == "en" else "निरोगी पिके" if lang == "mr" else "स्वस्थ फसलें",
        "Avg Confidence" if lang == "en" else "सरासरी विश्वासार्हता" if lang == "mr" else "औसत आत्मविश्वास"
    ]
    
    for col, value, label in zip(
        [c1, c2, c3, c4],
        [
            stats["total"],
            stats["diseases"],
            stats["healthy"],
            f"{stats['avg_conf']:.1f}%",
        ],
        labels,
    ):
        with col:
            render_metric_card(str(value), label)

    st.markdown("---")

    # Localize buttons
    export_col, clear_col = st.columns([2, 1])
    with export_col:
        st.download_button(
            t("export_csv_btn", lang),
            data=export_history_csv(settings.db_path),
            file_name="cropguard_scan_history.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with clear_col:
        if st.button(t("clear_history_btn", lang), type="secondary", use_container_width=True):
            removed = clear_history(settings.db_path)
            st.success(t("cleared_scans", lang))
            st.rerun()

    for row in history:
        healthy = "healthy" in row["disease"].lower()
        icon = "✅" if healthy else "⚠️"
        
        # Translate values for display
        disp_crop = translate_crop(row["crop"], lang)
        disp_disease = translate_disease_name(row["disease"], lang)
        disp_severity = translate_term(row.get("severity") or "N/A", lang)

        with st.expander(f"{icon}  {disp_crop} — {disp_disease}  |  {row['date']}"):
            a, b, c = st.columns(3)
            a.metric("Crop" if lang == "en" else "पीक" if lang == "mr" else "फसल", disp_crop)
            b.metric("Confidence" if lang == "en" else "विश्वासार्हता" if lang == "mr" else "आत्मविश्वास", f"{row['conf']:.1f}%")
            c.metric("Severity" if lang == "en" else "तीव्रता" if lang == "mr" else "गंभीरता", disp_severity)
            if row.get("class_key"):
                st.caption(f"{t('expert_class', lang)}: `{row['class_key']}`")


def escape_html(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
