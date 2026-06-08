"""Disease library tab. Localized for regional agricultural context."""

from __future__ import annotations

from typing import Any

import streamlit as st

from cropguard.localization import t, translate_disease_info, translate_term
from cropguard.utils import escape_html, format_class_label

TYPE_COLORS = {
    "Fungal": "#f59e0b",
    "Bacterial": "#ef4444",
    "Viral": "#8b5cf6",
    "Pest": "#06b6d4",
    "Healthy": "#10b981",
}


def _filter_entries(
    kb: dict[str, Any],
    search: str,
    type_filter: str,
    lang: str = "en"
) -> dict[str, Any]:
    search_l = search.lower().strip()
    filtered: dict[str, Any] = {}
    for key, info in kb.items():
        # kb is already translated, use info directly
        raw_type = info.get("raw_type", info.get("type", "Unknown"))
        if type_filter != "All" and raw_type != type_filter:
            continue
            
        if search_l and not any(
            search_l in str(field).lower()
            for field in (key, info.get("common_name"), info.get("crop"), info.get("type"))
        ):
            continue
        filtered[key] = info
    return filtered


def render_library_tab(kb: dict[str, Any], lang: str = "en") -> None:
    st.markdown("### " + t("disease_library_title", lang))

    if not kb:
        st.warning("Knowledge base not loaded. Check disease_knowledge_base.json.")
        return

    c1, c2 = st.columns([2, 1])
    with c1:
        search = st.text_input(
            "Search",
            placeholder=t("search_placeholder", lang),
            label_visibility="collapsed",
            key="lib_search_input"
        )
    with c2:
        # Standard filter types
        type_options = ["All", "Fungal", "Bacterial", "Viral", "Pest", "Healthy"]
        type_filter = st.selectbox(
            "Type",
            type_options,
            format_func=lambda x: t("all_types", lang) if x == "All" else translate_term(x, lang),
            label_visibility="collapsed",
            key="lib_type_filter"
        )

    filtered = _filter_entries(kb, search, type_filter, lang=lang)
    
    count_text = (
        f"**{len(filtered)} of {len(kb)} entries**" 
        if lang == "en" else f"**{len(kb)} पैकी {len(filtered)} नोंदी आढळल्या**"
        if lang == "mr" else f"**{len(kb)} में से {len(filtered)} प्रविष्टियां मिलीं**"
    )
    st.markdown(count_text)

    if not filtered:
        st.info(t("no_match", lang))
        return

    keys = list(filtered.keys())
    selected = st.selectbox(
        t("full_details", lang),
        keys,
        format_func=lambda k: filtered[k].get("common_name", format_class_label(k)),
        key="lib_view_details_selector"
    )

    if selected:
        info = filtered[selected]
        raw_type = kb[selected].get("raw_type", kb[selected].get("type", "Healthy"))
        color = TYPE_COLORS.get(raw_type, "#6b7280")
        
        st.markdown(
            f"""
            <div class="result-card" style="border-left:5px solid {color};box-shadow:var(--shadow);background:var(--card-bg);">
              <div class="disease-name" style="color:var(--text-color);">{escape_html(info.get('common_name', selected))}</div>
              <div style="margin:0.5rem 0;">
                <span class="info-chip">🌱 {escape_html(info.get('crop', '?'))}</span>
                <span class="info-chip">🦠 {escape_html(info.get('type', '?'))}</span>
                <span class="info-chip">⚠️ {escape_html(info.get('severity', '?'))}</span>
              </div>
              <div style="color:var(--text-muted);font-size:0.85rem;margin-top:0.5rem;">
                <b>{t('cause', lang)}:</b> {escape_html(info.get('cause', ''))}
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        left_c, right_c = st.columns(2)
        
        with left_c:
            if info.get("symptoms"):
                st.markdown("#### " + t("symptoms", lang))
                for symptom in info["symptoms"]:
                    st.markdown(f"- {symptom}")

            if info.get("prevention"):
                st.markdown("#### " + t("prevention", lang))
                for step in info["prevention"]:
                    st.markdown(f"- {step}")

        with right_c:
            if info.get("medicines"):
                chemical_meds = [m for m in info["medicines"] if m.get("name") != "No chemical cure available"]
                if chemical_meds:
                    st.markdown("#### " + t("medicines", lang) + " (Chemical)")
                    for med in chemical_meds:
                        st.markdown(
                            f"- **{med.get('name')}** — {med.get('dose')} · {med.get('frequency')}"
                        )
            
            if info.get("organic_alternatives"):
                st.markdown("#### " + t("organic_tab", lang))
                for item in info["organic_alternatives"]:
                    st.markdown(f"- {item}")

            if info.get("do_not"):
                st.markdown("#### " + t("do_not", lang))
                for item in info["do_not"]:
                    st.markdown(f"- {item}")

    st.markdown("---")
    
    # Render bottom grid
    cols = st.columns(3)
    for index, key in enumerate(filtered.keys()):
        val = filtered[key]
        raw_type = kb[key].get("raw_type", kb[key].get("type", "Healthy"))
        color = TYPE_COLORS.get(raw_type, "#6b7280")
        
        with cols[index % 3]:
            st.markdown(
                f"""
                <div class="lib-card" style="border-left:3px solid {color};background:var(--card-bg);">
                  <div style="font-weight:600;color:var(--text-color);font-size:0.95rem;">
                    {escape_html(val.get('common_name', key))}
                  </div>
                  <div style="color:var(--text-muted);font-size:0.8rem;margin-top:0.2rem;">
                    🌱 {escape_html(val.get('crop', '?'))} ·
                    <span style="color:{color};font-weight:600;">{escape_html(val.get('type', '?'))}</span>
                  </div>
                  <div style="color:var(--text-muted);font-size:0.75rem;margin-top:0.3rem;opacity:0.8;">
                    Severity: {escape_html(val.get('severity', 'N/A'))}
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
