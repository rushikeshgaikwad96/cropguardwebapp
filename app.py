"""
CropGuard AI — Production Streamlit Application (v4.0)
Intelligent Crop Disease Detection & Management System
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from cropguard.config import APP_VERSION, get_settings
from cropguard.database import get_feedback_stats, init_db
from cropguard.localization import t, translate_term, get_translated_kb
from cropguard.knowledge import load_class_names, load_knowledge_base
from cropguard.model_service import load_model, ModelLoadResult
from cropguard.styles import inject_styles
from cropguard.ui.about_tab import render_about_tab
from cropguard.ui.compare_tab import render_compare_tab
from cropguard.ui.components import render_hero
from cropguard.ui.dashboard_tab import render_dashboard_tab
from cropguard.ui.detection_tab import render_detection_tab
from cropguard.ui.history_tab import render_history_tab
from cropguard.ui.library_tab import render_library_tab

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("cropguard")

# Initialise Settings
settings = get_settings()

st.set_page_config(
    page_title="CropGuard AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 1. Sidebar Control Center
with st.sidebar:
    st.markdown("## ⚙️ " + ("नियंत्रण केंद्र" if st.session_state.get("language") == "mr" else "नियंत्रण केंद्र" if st.session_state.get("language") == "hi" else "Control Center"))
    
    # Navigation Option Radio (Stripe/Linear styled sidebar navigation)
    st.markdown("### 🧭 Navigation / विभाग")
    
    # Custom Sidebar Navigation Menu
    menu_options = [
        "🔍  Detect / तपासणी",
        "📊  Dashboard / डॅशबोर्ड",
        "📋  History / इतिहास",
        "📚  Library / लायब्ररी",
        "⚖️  Compare / तुलना",
        "ℹ️  About / माहिती"
    ]
    
    active_nav = st.radio(
        "Select Page",
        menu_options,
        label_visibility="collapsed",
        key="app_active_nav"
    )
    
    # Determine page selection
    active_page = "Detect"
    if "Detect" in active_nav:
        active_page = "Detect"
    elif "Dashboard" in active_nav:
        active_page = "Dashboard"
    elif "History" in active_nav:
        active_page = "History"
    elif "Library" in active_nav:
        active_page = "Library"
    elif "Compare" in active_nav:
        active_page = "Compare"
    elif "About" in active_nav:
        active_page = "About"
        
    st.markdown("---")

    # A. Language Selector
    lang = st.selectbox(
        "🌐 Language / भाषा / बोली",
        ["en", "hi", "mr"],
        format_func=lambda x: "English" if x == "en" else "हिंदी" if x == "hi" else "मराठी",
        key="app_language_selector"
    )
    st.session_state.language = lang

    # B. Theme Selector
    theme_name = st.selectbox(
        "🎨 Theme / थीम",
        ["Emerald Forest", "Midnight Gold", "Oceanic Blue"],
        key="app_theme_selector"
    )
    st.session_state.theme = theme_name

    # C. Dark / Light Mode Toggle
    dark_mode = st.toggle(
        "🌓 Dark Mode / डार्क मोड",
        value=True,
        key="app_dark_mode_toggle"
    )
    st.session_state.dark_mode = dark_mode

    # D. Model Selection Toggle (EfficientNetB3 vs B0)
    model_sel = st.selectbox(
        "🧠 AI Model / एआय मॉडेल",
        ["B3", "B0"],
        format_func=lambda x: "EfficientNetB3 (Deep & Robust)" if x == "B3" else "EfficientNetB0 (Lightweight & Fast)",
        key="app_model_selector"
    )
    st.session_state.model_selection = model_sel

    st.markdown("---")

    # E. Expert Mode toggle
    expert_mode = st.toggle(
        t("expert_mode", lang),
        value=False,
        help=t("expert_help", lang),
        key="app_expert_mode_toggle"
    )
    st.session_state.expert_mode = expert_mode

    # F. Weather input
    city = st.text_input(
        t("city_input", lang),
        value="",
        placeholder=t("city_placeholder", lang),
        help=t("city_help", lang),
        key="app_city_input"
    )
    st.session_state.city = city

# 2. Inject Dynamic Stylings dynamically
inject_styles(theme_name, dark_mode)

@st.cache_resource
def _cached_init_db(db_path: Path, legacy_path: Path | None = None) -> None:
    init_db(db_path, legacy_path=legacy_path)

# Initialize persistence
_cached_init_db(settings.db_path, legacy_path=settings.app_dir / "cropguard.db")

# 3. Model Resolve & Loader (Lazy-Loaded to prevent startup/rerun blocking)
if model_sel == "B3":
    paths = settings.model_b3_paths
    model_label = "EfficientNetB3 (Deep & Robust)"
else:
    paths = settings.model_b0_paths
    model_label = "EfficientNetB0 (Lightweight & Fast)"

app_dir_str = str(settings.app_dir)

# Initialize lazy model load state
if "loaded_models" not in st.session_state:
    st.session_state.loaded_models = set()

@st.cache_resource(show_spinner=False)
def _get_model_lazy(app_dir: str, paths: tuple[str, ...], model_type: str) -> ModelLoadResult:
    return load_model(app_dir, paths, model_type=model_type)

model_result = None
if active_page == "Detect" or model_sel in st.session_state.loaded_models:
    model_result = _get_model_lazy(app_dir_str, paths, model_sel)
    if model_result.model is not None:
        st.session_state.loaded_models.add(model_sel)
else:
    model_result = ModelLoadResult(model=None, source=None, error=None)

# Load classes & metadata
class_names = load_class_names(app_dir_str, settings.class_names_paths)
kb = load_knowledge_base(app_dir_str, settings.knowledge_base_paths)
feedback_stats = get_feedback_stats(settings.db_path)

# Initialize global UI session variables
for key, default in (
    ("results", None),
    ("weather", None),
    ("image_quality", None),
):
    if key not in st.session_state:
        st.session_state[key] = default

# Hero banner
render_hero()

# Model Loading Indicators & Status Pil
status_cols = st.columns([3, 1])
with status_cols[0]:
    if model_result.model is not None:
        status_msg = (
            f"✅ {t('active_model', lang)}: `{model_label}` — loaded successfully"
            if lang == "en" else f"✅ सक्रिय मॉडेल: `{model_label}` — लोड झाले आहे"
            if lang == "mr" else f"✅ सक्रिय मॉडेल: `{model_label}` — लोड झाले आहे"
        )
        st.success(status_msg)
    elif model_sel not in st.session_state.loaded_models and active_page != "Detect":
        status_msg = (
            f"🧠 {t('active_model', lang)}: `{model_label}` — ready (will load on first scan)"
            if lang == "en" else f"🧠 सक्रिय मॉडेल: `{model_label}` — तयार आहे (पहिल्या स्कॅनवर लोड होईल)"
            if lang == "mr" else f"🧠 सक्रिय मॉडेल: `{model_label}` — तयार आहे (पहिल्या स्कॅनवर लोड होईल)"
        )
        st.info(status_msg)
    else:
        st.error(model_result.error or "Model failed to load.")
        st.info("Check paths or ensure keras model weights exist.")
with status_cols[1]:
    st.caption(f"v{APP_VERSION}")

# 4. Sidebar System Status Localization
with st.sidebar:
    st.markdown("---")
    st.markdown("### " + t("sys_status", lang))
    
    if model_result.model:
        st_model_val = "✅ Ready"
    elif model_sel not in st.session_state.loaded_models and active_page != "Detect":
        st_model_val = "⏳ Ready on demand"
    else:
        st_model_val = "❌ Not loaded"
        
    st_weather_val = "✅ Active" if settings.openweather_api_key else "⚠️ Not set"
    
    st.markdown(
        f"""
        - **{t('model', lang)}:** {st_model_val}
        - **{t('classes', lang)}:** {len(class_names)}
        - **{t('kb_entries', lang)}:** {len(kb)} entries
        - **{t('weather_api', lang)}:** {st_weather_val}
        - **{t('user_rating', lang)}:** {feedback_stats['satisfaction_pct']:.0f}% ({feedback_stats['total']} votes)
        """
    )
    if not settings.openweather_api_key:
        st.caption("Add `OPENWEATHER_API_KEY` to `.streamlit/secrets.toml`.")

    st.markdown("---")
    st.markdown("**VI Sem B.Tech CS**  \nMini Project 2025-26")

# 5. Dynamic Multilingual Conditional Page Rendering (Lazy Loading)
if active_page == "Detect":
    render_detection_tab(
        settings=settings,
        model_result=model_result,
        class_names=class_names,
        kb=kb,
        city=city,
        expert_mode=expert_mode,
        lang=lang,
    )
elif active_page == "Dashboard":
    render_dashboard_tab(settings, lang=lang)
elif active_page == "History":
    render_history_tab(settings, lang=lang)
elif active_page == "Library":
    translated_kb = get_translated_kb(kb, lang)
    render_library_tab(translated_kb, lang=lang)
elif active_page == "Compare":
    translated_kb = get_translated_kb(kb, lang)
    render_compare_tab(translated_kb, lang=lang)
elif active_page == "About":
    render_about_tab()
