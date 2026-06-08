"""Side-by-side disease comparison (Plantix / textbook style). Localized."""

from __future__ import annotations

from typing import Any

import streamlit as st

from cropguard.localization import t, translate_disease_info, translate_term
from cropguard.utils import escape_html, format_class_label


def _render_disease_column(title: str, key: str, info: dict[str, Any], color: str, lang: str = "en") -> None:
    st.markdown(
        f"""
        <div class="result-card" style="border-top:3px solid {color};min-height:360px;background:var(--card-bg);">
          <h4 style="color:{color};margin:0 0 0.5rem 0;font-weight:700;">{escape_html(title)}</h4>
          <div class="disease-name" style="font-size:1.4rem;color:var(--text-color);">
            {escape_html(info.get('common_name', format_class_label(key)))}
          </div>
          <div style="margin:0.5rem 0;">
            <span class="info-chip">🌱 {escape_html(info.get('crop','?'))}</span>
            <span class="info-chip">🦠 {escape_html(info.get('type','?'))}</span>
            <span class="info-chip">⚠️ {escape_html(info.get('severity','?'))}</span>
          </div>
          <div style="color:var(--text-muted);font-size:0.85rem;margin-top:0.5rem;">
            <b>{t('cause', lang)}:</b> {escape_html(info.get('cause','—'))}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if info.get("symptoms"):
        st.markdown("**" + t("symptoms", lang) + "**")
        for s in info["symptoms"][:4]:
            st.caption(f"• {s}")

    if info.get("medicines"):
        chemical_meds = [m for m in info["medicines"] if m.get("name") != "No chemical cure available"]
        if chemical_meds:
            st.markdown("**" + t("medicines", lang) + " (Chemical)**")
            for med in chemical_meds[:2]:
                st.caption(f"🧪 {med['name']} — {med.get('dose', '')}")

    if info.get("prevention"):
        st.markdown("**" + t("prevention_tab", lang) + "**")
        st.caption(f"• {info['prevention'][0]}")


def render_compare_tab(kb: dict[str, Any], lang: str = "en") -> None:
    st.markdown("### " + t("compare_title", lang))
    st.caption(t("compare_subtitle", lang))

    if not kb:
        st.warning("Knowledge base not loaded.")
        return

    keys = sorted(kb.keys(), key=lambda k: kb[k].get("common_name", k))
    
    # Pre-localize selector labels using the pre-translated kb directly
    labels = {k: kb[k].get("common_name", format_class_label(k)) for k in keys}

    c1, c2 = st.columns(2)
    with c1:
        key_a = st.selectbox(
            "Disease A" if lang == "en" else "रोग अ (Disease A)",
            keys,
            format_func=lambda k: labels[k],
            key="compare_a_select",
        )
    with c2:
        key_b = st.selectbox(
            "Disease B" if lang == "en" else "रोग ब (Disease B)",
            keys,
            index=min(1, len(keys) - 1),
            format_func=lambda k: labels[k],
            key="compare_b_select",
        )

    if key_a == key_b:
        st.warning(t("select_diff", lang))
        return

    # Use pre-translated info sets directly
    info_a = kb[key_a]
    info_b = kb[key_b]
    
    color_a = "#3b82f6"
    color_b = "#f59e0b"

    col_a, col_b = st.columns(2)
    with col_a:
        _render_disease_column("Disease A" if lang == "en" else "रोग अ", key_a, info_a, color_a, lang=lang)
    with col_b:
        _render_disease_column("Disease B" if lang == "en" else "रोग ब", key_b, info_b, color_b, lang=lang)

    st.markdown("---")
    st.markdown(f"#### {t('quick_diff', lang)}")
    
    rows = [
        ("Crop" if lang == "en" else "पीक" if lang == "mr" else "फसल", info_a.get("crop"), info_b.get("crop")),
        ("Type" if lang == "en" else "प्रकार" if lang == "mr" else "प्रकार", info_a.get("type"), info_b.get("type")),
        ("Severity" if lang == "en" else "तीव्रता" if lang == "mr" else "गंभीरता", info_a.get("severity"), info_b.get("severity")),
        ("Spread conditions" if lang == "en" else "प्रसार वाढ हवामान" if lang == "mr" else "प्रसार मौसम", info_a.get("spread_conditions"), info_b.get("spread_conditions")),
    ]
    for label, a, b in rows:
        same = a == b
        icon = "✅" if same else "↔️"
        st.markdown(f"{icon} **{label}:** {a or '—'} vs {b or '—'}")
