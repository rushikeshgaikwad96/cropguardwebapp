"""Disease detection tab with A+ advisory features. Localized for regional agricultural use."""

from __future__ import annotations

import logging
from datetime import datetime
from typing import Any

import streamlit as st
from PIL import Image, UnidentifiedImageError

from cropguard.config import MAX_UPLOAD_MB, Settings
from cropguard.database import get_last_scan_id, save_scan
from cropguard.export_report import build_json_report
from cropguard.image_quality import analyze_image_quality
from cropguard.knowledge import lookup_disease
from cropguard.localization import t, translate_disease_info, translate_crop
from cropguard.model_service import ModelLoadResult, predict
from cropguard.pdf_report import build_pdf_report
from cropguard.ui.advisor_panels import (
    render_cost_panel,
    render_feedback_panel,
    render_image_quality_panel,
    render_seasonal_panel,
    render_similar_diseases_panel,
    render_treatment_plan_panel,
    render_urgency_panel,
)
from cropguard.ui.components import (
    display_name_for,
    render_disease_details,
    render_result_header,
    render_weather_card,
)
from cropguard.utils import confidence_level, format_class_short, is_healthy, escape_html
from cropguard.weather_service import fetch_weather, weather_alerts

logger = logging.getLogger(__name__)

CROP_QUICK_TIPS = {
    "Tomato": {
        "en": "Focus on lower leaves; early blight shows concentric rings.",
        "hi": "निचली पत्तियों पर ध्यान केंद्रित करें; अगेती झुलसा (Early Blight) में संकेंद्रित छल्ले दिखाई देते हैं।",
        "mr": "खालच्या पानांवर लक्ष केंद्रित करा; लवकर येणाऱ्या करप्यामध्ये वर्तुळाकार रिंग दिसतात."
    },
    "Potato": {
        "en": "Photograph both leaf top and underside for blight signs.",
        "hi": "झुलसा रोग के लक्षणों के लिए पत्ती के ऊपर और नीचे दोनों तरफ का फोटो लें।",
        "mr": "करपा रोगाच्या लक्षणांसाठी पानाच्या वरच्या आणि खालच्या दोन्ही बाजूंचे फोटो घ्या."
    },
    "Corn (maize)": {
        "en": "Include lesions along leaf length for rust identification.",
        "hi": "गेरूआ (Rust) रोग की पहचान के लिए पत्ती की लंबाई में बने घावों को शामिल करें।",
        "mr": "तांबेरा रोगाच्या अचूक निदानासाठी पानावरील लांबट डाग फोटोमध्ये घ्यावेत."
    },
    "Grape": {
        "en": "Capture cluster zone and leaf together when possible.",
        "hi": "यदि संभव हो तो फलों के गुच्छे और पत्ती को एक साथ कैमरे में कैद करें।",
        "mr": "शक्य असल्यास द्राक्षाचा घड आणि पान एकत्र फोटोमध्ये घ्यावे."
    },
    "Apple": {
        "en": "Include fruit surface if scab or rot is suspected.",
        "hi": "यदि पपड़ी (Scab) या सड़न (Rot) का संदेह हो तो फल की सतह को भी फोटो में लें।",
        "mr": "सफरचंदावर खरुज (Scab) किंवा सडण्याचा प्रादुर्भाव वाटल्यास फळाचा फोटोही घ्यावा."
    },
}


def _validate_upload(uploaded: Any) -> tuple[Image.Image | None, str | None]:
    if uploaded.size > MAX_UPLOAD_MB * 1024 * 1024:
        return None, f"File too large. Maximum size is {MAX_UPLOAD_MB} MB."

    try:
        image = Image.open(uploaded)
        image.load()
        return image, None
    except UnidentifiedImageError:
        return None, "Could not read image. Please upload JPG or PNG."
    except Exception as exc:
        logger.exception("Image validation failed")
        return None, f"Invalid image file: {exc}"


def render_detection_tab(
    *,
    settings: Settings,
    model_result: ModelLoadResult,
    class_names: list[str],
    kb: dict[str, Any],
    city: str,
    expert_mode: bool = False,
    lang: str = "en"
) -> None:
    # 1. Ag-Tech Plantix Feature Pills
    st.markdown(
        f"""
        <span class="feature-pill">🔍 {t('photo_quality', lang)}</span>
        <span class="feature-pill">📅 {t('treatment_plan', lang)}</span>
        <span class="feature-pill">⚡ {t('urgency_score', lang)}</span>
        <span class="feature-pill">💰 {t('cost_estimator', lang)}</span>
        <span class="feature-pill">📄 {t('json_export', lang)}</span>
        """,
        unsafe_allow_html=True,
    )

    # 2. Collapsible Quick photography tips to clean up upper fold vertical space
    crops = sorted({v.get("crop", "") for v in kb.values() if v.get("crop")})
    
    with st.expander("💡 " + t("quick_crop_guide", lang), expanded=False):
        selected_crop = st.selectbox(
            t("quick_crop_guide", lang),
            [t("general", lang)] + crops,
            help=t("quick_crop_help", lang),
            key="detection_crop_guide_selector"
        )
        
        if selected_crop != t("general", lang):
            # Find raw English name key to lookup tips
            raw_crop_key = None
            for k, v in kb.items():
                if v.get("crop") == selected_crop:
                    raw_crop_key = selected_crop
                    break
            if not raw_crop_key:
                # Fallback direct match
                raw_crop_key = selected_crop
                
            tip_dict = CROP_QUICK_TIPS.get(raw_crop_key) or CROP_QUICK_TIPS.get("Tomato")
            tip = tip_dict.get(lang, tip_dict.get("en"))
            if tip:
                st.info(f"💡 **{selected_crop} tip:** {tip}")

    # 3. Dynamic columns
    left, right = st.columns([1, 1.2], gap="large")

    with left:
        st.markdown(f"### {t('upload_leaf', lang)}")
        uploaded = st.file_uploader(
            "leaf",
            type=["jpg", "jpeg", "png"],
            label_visibility="collapsed",
            help=t("upload_help", lang),
        )

        if uploaded:
            image, error = _validate_upload(uploaded)
            if error:
                st.error(error)
                st.session_state.results = None
                return

            quality = analyze_image_quality(image)
            st.session_state.image_quality = quality
            render_image_quality_panel(quality, lang=lang)

            st.image(image, caption="Uploaded Leaf", use_container_width=True)

            if city.strip():
                with st.spinner(t("fetching_weather", lang)):
                    weather = fetch_weather(city, settings.openweather_api_key)
                st.session_state.weather = weather
                if weather:
                    render_weather_card(weather)
                elif not settings.openweather_api_key:
                    st.info(t("weather_disabled", lang))
                else:
                    st.warning(t("weather_failed", lang))

            analyze_disabled = model_result.model is None
            if not quality.ready_for_ai:
                st.warning(t("low_quality_warn", lang))

            # Analysis Button localization
            if st.button(
                t("analyze_btn", lang),
                use_container_width=True,
                type="primary",
                disabled=analyze_disabled,
            ):
                with st.spinner(t("analyzing", lang)):
                    try:
                        # Clear old PDF reports from session state
                        for key in list(st.session_state.keys()):
                            if key.startswith("pdf_bytes_"):
                                del st.session_state[key]
                                
                        results = predict(image, model_result.model, class_names)
                        st.session_state.results = [
                            {"class": r.class_name, "conf": r.confidence}
                            for r in results
                        ]
                        st.session_state.last_upload_name = uploaded.name
                    except Exception as exc:
                        logger.exception("Prediction failed")
                        st.error(f"Analysis failed: {exc}")
                        st.session_state.results = None
        else:
            st.session_state.results = None
            st.markdown(
                f"""
                <div class="upload-box">
                  <div style="font-size:3rem;">🍃</div>
                  <div style="color:var(--text-muted);font-size:1rem;margin-top:0.5rem;font-weight:600;">
                    {escape_html(t('drag_drop', lang))}
                  </div>
                  <div style="color:var(--text-muted);font-size:0.82rem;margin-top:0.3rem;">
                    JPG · JPEG · PNG
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.info(t("upload_instructions", lang))

    with right:
        results = st.session_state.get("results")

        if not results:
            st.markdown(
                f"""
                <div style="padding:4.5rem 2rem;text-align:center;color:var(--text-muted);">
                  <div style="font-size:4rem;opacity:0.25;">🔍</div>
                  <div style="font-size:1.2rem;margin-top:1rem;font-weight:700;">
                    {escape_html(t('results_appear', lang))}
                  </div>
                  <div style="font-size:0.85rem;margin-top:0.5rem;opacity:0.8;">
                    {escape_html(t('upload_first', lang))}
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            return

        top = results[0]
        class_key = top["class"]
        conf = top["conf"]
        
        # 4. Multilingual Translation hook for Disease Lookup
        raw_info = lookup_disease(kb, class_key)
        info = translate_disease_info(raw_info, lang)
        
        healthy = is_healthy(class_key)
        dtype = info.get("type", "Unknown")
        weather = st.session_state.get("weather")
        display = display_name_for(class_key, info)
        quality = st.session_state.get("image_quality")

        # Confidence message translation
        level = confidence_level(conf)
        if level == "very_low":
            st.error(t("very_low_conf", lang) + f" ({conf:.1f}%)")
        elif level == "low":
            st.warning(t("low_conf", lang) + f" ({conf:.1f}%)")
        elif level == "medium":
            st.info(t("mod_conf", lang) + f" ({conf:.1f}%)")

        scan_id: int | None = None
        save_key = f"saved_{class_key}_{conf:.0f}"
        if save_key not in st.session_state:
            try:
                save_scan(
                    settings.db_path,
                    crop=raw_info.get("crop", class_key.split("___")[0]),
                    disease=display_name_for(class_key, raw_info),
                    class_key=class_key,
                    conf=conf,
                    severity=raw_info.get("severity", "N/A"),
                )
                scan_id = get_last_scan_id(settings.db_path)
                st.session_state[save_key] = True
                st.session_state.last_scan_id = scan_id
            except Exception as exc:
                logger.exception("Failed to save scan")
                st.warning(t("save_history_fail", lang) + str(exc))
        else:
            scan_id = st.session_state.get("last_scan_id")

        # Urgency panel
        render_urgency_panel(
            healthy=healthy,
            severity=raw_info.get("severity", "Medium"),
            confidence=conf,
            disease_type=raw_info.get("type", "Unknown"),
            weather=weather,
            lang=lang
        )

        # Header metrics
        render_result_header(
            healthy=healthy,
            display_name=display,
            crop=info.get("crop", "?"),
            dtype=dtype,
            severity=info.get("severity", "?"),
            confidence=conf,
            cause=info.get("cause", "Unknown"),
        )

        if healthy:
            st.balloons()
            st.success(t("healthy_msg", lang))
            render_seasonal_panel(info.get("crop", "General"), lang=lang)
        else:
            if weather:
                # Dynamic weather propagation alerts
                for alert in weather_alerts(weather, raw_info.get("type", "")):
                    st.markdown(
                        f'<div class="alert-high">🚨 {alert}</div>',
                        unsafe_allow_html=True,
                    )

            # Prescriptive Tabs (Plantix layout)
            render_treatment_plan_panel(info, conf, lang=lang)
            render_seasonal_panel(info.get("crop", "?"), lang=lang)

            # Cost estimates
            medicines = [
                m for m in (info.get("medicines") or [])
                if m.get("name") != "No chemical cure available"
            ]
            
            with st.expander(t("cost_panel_title", lang), expanded=False):
                render_cost_panel(medicines, lang=lang)

            render_similar_diseases_panel(class_key, kb, results, lang=lang)

        # Top predictions list
        with st.expander(t("top_predictions", lang), expanded=expert_mode):
            for index, item in enumerate(results, 1):
                label = format_class_short(item["class"])
                st.write(f"**{index}. {label}** — {item['conf']:.1f}%")
                st.progress(min(item["conf"] / 100, 1.0))
                if expert_mode:
                    st.caption(f"`{item['class']}`")

        if not healthy and info:
            render_disease_details(info)

        if info.get("spread_conditions") and expert_mode:
            st.markdown(f"**Spread conditions:** {info['spread_conditions']}")

        render_feedback_panel(settings.db_path, scan_id, lang=lang)

        st.markdown("---")
        export_col, pdf_col = st.columns(2)
        with export_col:
            json_bytes = build_json_report(
                class_key=class_key,
                info=raw_info,
                confidence=conf,
                results=results,
                weather=weather,
                city=city,
                quality=quality,
            )
            st.download_button(
                t("export_json_btn", lang),
                data=json_bytes,
                file_name=f"CropGuard_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
                mime="application/json",
                use_container_width=True,
            )
        with pdf_col:
            pdf_state_key = f"pdf_bytes_{class_key}_{conf:.0f}_{lang}"
            if st.button(t("generate_pdf_btn", lang), use_container_width=True):
                with st.spinner(t("generating_pdf", lang)):
                    try:
                        # Call compiler and pass actual PIL Leaf Image + lang
                        pdf_bytes = build_pdf_report(
                            class_key=class_key,
                            info=raw_info,
                            confidence=conf,
                            weather=weather,
                            city=city,
                            leaf_image=image,
                            lang=lang
                        )
                        st.session_state[pdf_state_key] = pdf_bytes
                    except Exception as exc:
                        logger.exception("PDF generation failed")
                        st.error(t("pdf_error", lang) + str(exc))
            
            if pdf_state_key in st.session_state:
                st.download_button(
                    t("download_pdf_btn", lang),
                    data=st.session_state[pdf_state_key],
                    file_name=f"CropGuard_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )
