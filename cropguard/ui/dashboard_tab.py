"""Farm analytics dashboard — insights from scan history, NDVI feeds, and scouting logs."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from cropguard.analytics import build_dashboard_data
from cropguard.config import Settings
from cropguard.database import get_feedback_stats, get_history_stats
from cropguard.localization import t
from cropguard.ui.components import render_metric_card


def render_dashboard_tab(settings: Settings, lang: str = "en") -> None:
    # Set headers
    dash_title = t("scan_history_title", lang) if lang != "en" else "📊 Farm Insights Dashboard"
    dash_subtitle = t("scouting_subtitle", lang) if lang != "en" else "Analytics built from your scan history — like ag-tech farm management tools."
    
    st.markdown(f"### {dash_title}")
    st.caption(dash_subtitle)

    stats = get_history_stats(settings.db_path)
    feedback = get_feedback_stats(settings.db_path)
    data = build_dashboard_data(settings.db_path)

    # 1. Analytics KPI Metrics Row
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_metric_card(
            str(stats["total"]), 
            "Total Scans" if lang == "en" else "एकूण स्कॅन" if lang == "mr" else "कुल स्कैन"
        )
    with k2:
        render_metric_card(
            str(stats["diseases"]), 
            "Diseases Found" if lang == "en" else "आढळलेले रोग" if lang == "mr" else "पाए गए रोग"
        )
    with k3:
        render_metric_card(
            f"{stats['avg_conf']:.1f}%", 
            "Avg Confidence" if lang == "en" else "सरासरी विश्वासार्हता" if lang == "mr" else "औसत आत्मविश्वास"
        )
    with k4:
        render_metric_card(
            f"{feedback['satisfaction_pct']:.0f}%" if feedback["total"] else "—",
            "User Satisfaction" if lang == "en" else "वापरकर्ता समाधान" if lang == "mr" else "उपयोगकर्ता संतुष्टि",
        )

    # 2. Agrio-Inspired NDVI Satellite & Drone Widget
    st.markdown("---")
    st.markdown(f"#### {t('ndvi_title', lang)}")
    st.caption(t("ndvi_subtitle", lang))

    # Dynamic columns for NDVI Map and NDVI Trend Chart
    m_left, m_right = st.columns([1, 1.2], gap="large")
    with m_left:
        st.markdown(f"##### 🛰️ {t('plot_status', lang)}")
        
        # Plot A-1 (Healthy)
        st.markdown(
            f"""
            <div style="background:var(--card-bg);border:1px solid var(--card-border);border-radius:12px;padding:0.9rem;margin-bottom:0.6rem;display:flex;justify-content:space-between;align-items:center;box-shadow:var(--shadow);">
              <div>
                <span style="font-weight:700;color:var(--text-color);">Sector Plot A-14</span><br>
                <span style="font-size:0.8rem;color:var(--text-muted);">Crop: Tomato · Area: 2.5 Acres</span>
              </div>
              <div style="text-align:right;">
                <span class="status-pill" style="background:#d1e7dd;color:#0f5132;">NDVI: 0.82 (Healthy 🟢)</span>
              </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Plot B-2 (Mild Stress)
        st.markdown(
            f"""
            <div style="background:var(--card-bg);border:1px solid var(--card-border);border-radius:12px;padding:0.9rem;margin-bottom:0.6rem;display:flex;justify-content:space-between;align-items:center;box-shadow:var(--shadow);">
              <div>
                <span style="font-weight:700;color:var(--text-color);">Sector Plot B-02</span><br>
                <span style="font-size:0.8rem;color:var(--text-muted);">Crop: Potato · Area: 1.8 Acres</span>
              </div>
              <div style="text-align:right;">
                <span class="status-pill" style="background:#fff3cd;color:#664d03;">NDVI: 0.58 (Mild Stress 🟡)</span>
              </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Plot C-1 (Blight Hotspot)
        st.markdown(
            f"""
            <div style="background:var(--card-bg);border:1px solid var(--card-border);border-radius:12px;padding:0.9rem;margin-bottom:0.6rem;display:flex;justify-content:space-between;align-items:center;box-shadow:var(--shadow);">
              <div>
                <span style="font-weight:700;color:var(--text-color);">Sector Plot C-01</span><br>
                <span style="font-size:0.8rem;color:var(--text-muted);">Crop: Tomato · Area: 3.0 Acres</span>
              </div>
              <div style="text-align:right;">
                <span class="status-pill" style="background:#f8d7da;color:#842029;">NDVI: 0.35 (Critical Spot 🔴)</span>
              </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m_right:
        st.markdown("##### 📈 4-Week NDVI Vegetation Trend")
        ndvi_history = {
            "Week 1": [0.84, 0.78, 0.72],
            "Week 2": [0.83, 0.70, 0.55],
            "Week 3": [0.82, 0.64, 0.42],
            "Week 4": [0.82, 0.58, 0.35]
        }
        ndvi_df = pd.DataFrame(ndvi_history, index=["Plot A-14", "Plot B-02", "Plot C-01"]).T
        st.line_chart(ndvi_df)

    # 3. Agrio-Inspired Workgroup Operations & Scouting Tasks
    st.markdown("---")
    st.markdown(f"#### {t('scouting_title', lang)}")
    
    # Styled scouting operational tasks
    s_col1, s_col2, s_col3 = st.columns(3)
    with s_col1:
        st.markdown(
            f"""
            <div style="background:var(--card-bg);border:1.5px solid rgba(239, 68, 68, 0.3);border-radius:12px;padding:1rem;box-shadow:var(--shadow);">
              <span class="status-pill" style="background:#f8d7da;color:#842029;margin-bottom:0.5rem;">{t('assigned', lang)} · High Priority</span>
              <h5 style="margin:0.4rem 0;color:var(--text-color);">Plot C-01 Chemical Spray</h5>
              <p style="font-size:0.8rem;color:var(--text-muted);margin:0;">Apply Metalaxyl + Mancozeb (2.5g/L) to suppress Late Blight propagation.</p>
              <div style="font-size:0.75rem;color:var(--text-muted);margin-top:0.6rem;">Owner: Operator Satish · Due: 24 hrs</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with s_col2:
        st.markdown(
            f"""
            <div style="background:var(--card-bg);border:1.5px solid rgba(245, 158, 11, 0.3);border-radius:12px;padding:1rem;box-shadow:var(--shadow);">
              <span class="status-pill" style="background:#fff3cd;color:#664d03;margin-bottom:0.5rem;">In Progress · Medium Priority</span>
              <h5 style="margin:0.4rem 0;color:var(--text-color);">Plot B-02 Debris Clearance</h5>
              <p style="font-size:0.8rem;color:var(--text-muted);margin:0;">Clear fallen potato debris and mummified tubers to stop early blight spores.</p>
              <div style="font-size:0.75rem;color:var(--text-muted);margin-top:0.6rem;">Owner: Operator Ramesh · Due: 2 days</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with s_col3:
        st.markdown(
            f"""
            <div style="background:var(--card-bg);border:1.5px solid rgba(16, 185, 129, 0.3);border-radius:12px;padding:1rem;box-shadow:var(--shadow);">
              <span class="status-pill" style="background:#d1e7dd;color:#0f5132;margin-bottom:0.5rem;">{t('completed', lang)} · Regular</span>
              <h5 style="margin:0.4rem 0;color:var(--text-color);">Plot A-14 Soil Moisture Check</h5>
              <p style="font-size:0.8rem;color:var(--text-muted);margin:0;">Fitted smart IoT soil probe calibrator. Plots read balanced moisture (68%).</p>
              <div style="font-size:0.75rem;color:var(--text-muted);margin-top:0.6rem;">Completed by Agronomist Patil · 4 hrs ago</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # 4. Standard Scan History Trends & Charts
    if data.get("empty"):
        st.markdown("---")
        st.info(
            "No scan data yet. Run a few analyses in the Detection tab to unlock historical charts and trends."
            if lang == "en" else "अद्याप कोणताही स्कॅनिंग डेटा नाही. ऐतिहासिक आलेख आणि कल अनलॉक करण्यासाठी आधी विश्लेषण करा."
            if lang == "mr" else "अभी तक कोई स्कैन डेटा नहीं है। ऐतिहासिक चार्ट और रुझानों को अनलॉक करने के लिए पहले विश्लेषण करें."
        )
        _render_demo_preview(lang)
        return

    st.markdown("---")
    st.markdown(
        "#### " + ("ऐतिहासिक कल आणि विश्लेषण" if lang == "mr" else "ऐतिहासिक रुझान और विश्लेषण" if lang == "hi" else "📊 Scan History Trends & Analytics")
    )
    left, right = st.columns(2)

    with left:
        st.markdown("##### 🌾 Top Crops Scanned" if lang == "en" else "##### 🌾 सर्वाधिक स्कॅन केलेली पिके" if lang == "mr" else "##### 🌾 सर्वाधिक स्कैन की गई फसलें")
        crop_df = pd.DataFrame(
            {"scans": list(data["crop_counts"].values())},
            index=list(data["crop_counts"].keys()),
        )
        st.bar_chart(crop_df, color="#10b981")

        st.markdown("##### ⚠️ Disease Severity Mix" if lang == "en" else "##### ⚠️ रोगाची तीव्रता मिश्रण" if lang == "mr" else "##### ⚠️ रोग गंभीरता मिश्रण")
        if data["severity_counts"]:
            st.bar_chart(data["severity_counts"], color="#f59e0b")

    with right:
        st.markdown("##### 🦠 Most Detected Diseases" if lang == "en" else "##### 🦠 सर्वाधिक आढळलेले रोग" if lang == "mr" else "##### 🦠 सर्वाधिक पाए गए रोग")
        if data["disease_counts"]:
            st.bar_chart(data["disease_counts"], color="#ef4444")

        st.markdown("##### 📅 Scans Over Time" if lang == "en" else "##### ##### 📅 कालावधीनुसार एकूण स्कॅन्स" if lang == "mr" else "##### 📅 समयानुसार कुल स्कैन")
        if data["day_values"]:
            trend_df = pd.DataFrame(
                {"scans": data["day_values"]},
                index=data["day_labels"],
            )
            st.line_chart(trend_df)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("##### 🔬 Disease Type Breakdown" if lang == "en" else "##### 🔬 रोग प्रकारानुसार वर्गीकरण" if lang == "mr" else "##### 🔬 रोग प्रकारानुसार वर्गीकरण")
        if data["type_counts"]:
            st.bar_chart(data["type_counts"], color="#8b5cf6")
    with c2:
        st.markdown("##### 📈 Recent Confidence Trend" if lang == "en" else "##### 📈 विश्वासार्हतेचा कल" if lang == "mr" else "##### 📈 आत्मविश्वास का रुझान")
        if data["conf_trend"]:
            st.line_chart({"confidence %": data["conf_trend"]})
        
        healthy_rate_label = "Healthy scan rate" if lang == "en" else "निरोगी पीक स्कॅनिंग प्रमाण" if lang == "mr" else "स्वस्थ फसल स्कैन दर"
        st.metric(healthy_rate_label, f"{data['healthy_pct']:.1f}%")


def _render_demo_preview(lang: str = "en") -> None:
    """Show what dashboard will look like — motivates first scans."""
    preview_title = "Preview: what you'll see after scanning" if lang == "en" else "पूर्वावलोकन: स्कॅनिंगनंतर काय दिसेल" if lang == "mr" else "पूर्वावलोकन: स्कैन करने के बाद आपको क्या दिखाई देगा"
    with st.expander(preview_title, expanded=True):
        if lang == "mr":
            st.markdown(
                """
                - **पिकांचे वितरण** — तुम्ही सर्वाधिक स्कॅन केलेली पिके  
                - **रोगांची वारंवारता** — शेतातील वारंवार उद्भवणाऱ्या समस्या  
                - **तीव्रतेचा कल** — कालावधीनुसार कमी, मध्यम किंवा जास्त धोका  
                - **विश्वासार्हतेचा कल** — अलीकडील स्कॅनवरील मॉडेलची अचूकता  
                - **समाधान स्कोर** — प्रत्येक तपासणीनंतरच्या 👍/👎 अभिप्रायातून मिळणारे गुण  
                """
            )
        elif lang == "hi":
            st.markdown(
                """
                - **फसलों का वितरण** — आपके द्वारा सबसे अधिक स्कैन की गई फसलें  
                - **रोगों की आवृत्ति** — आपके खेतों में बार-बार आने वाली समस्याएं  
                - **गंभीरता का रुझान** — समयानुसार कम, मध्यम या अत्यधिक तीव्रता  
                - **आत्मविश्वास का रुझान** — हालिया स्कैन पर मॉडल का सटीकता स्तर  
                - **संतुष्टि स्कोर** — प्रत्येक विश्लेषण के बाद मिले 👍/👎 फीडबैक से प्राप्त अंक  
                """
            )
        else:
            st.markdown(
                """
                - **Crop distribution** — which crops you scan most  
                - **Disease frequency** — recurring problems in your field  
                - **Severity trends** — High vs Medium vs Low over time  
                - **Confidence trend** — model certainty on recent scans  
                - **Satisfaction score** — from 👍/👎 feedback after each diagnosis  
                """
            )
