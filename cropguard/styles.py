"""Global CSS and Dynamic Theme Engine for the CropGuard AI Streamlit app.
Supports Emerald Forest, Midnight Gold, and Oceanic Blue themes in both Dark and Light modes.
Flawlessly overrides Streamlit DOM components for perfect text visibility and responsive layout.
"""

from __future__ import annotations

import streamlit as st

# Stripe / Linear-Inspired flat modern palettes (no heavy gradient card fills, clean crisp borders)
THEME_PALETTES: dict[str, dict[str, dict[str, str]]] = {
    "Emerald Forest": {
        "dark": {
            "bg_color": "#0b0f19",      # Sleek Slate-Grey
            "sidebar_bg": "#0f172a",    # Slate 900
            "card_bg": "#1e293b",       # Slate 800
            "card_border": "#334155",   # Slate 700
            "text_color": "#f8fafc",    # Slate 50
            "text_muted": "#94a3b8",    # Slate 400
            "primary_color": "#34d399",  # Emerald 400
            "primary_gradient": "#10b981", # Emerald 500
            "primary_text": "#0b0f19",    # Dark text for light background
            "hero_gradient": "linear-gradient(135deg, #064e3b 0%, #065f46 100%)",
            "metric_value": "#10b981",
            "shadow": "0 4px 6px -1px rgba(0, 0, 0, 0.2), 0 2px 4px -2px rgba(0, 0, 0, 0.2)",
            "timeline_border": "rgba(16, 185, 129, 0.2)",
            "timeline_bg": "rgba(16, 185, 129, 0.08)"
        },
        "light": {
            "bg_color": "#f8fafc",      # Slate 50
            "sidebar_bg": "#f1f5f9",    # Slate 100
            "card_bg": "#ffffff",       # Pure White
            "card_border": "#e2e8f0",   # Slate 200
            "text_color": "#0f172a",    # Slate 900
            "text_muted": "#475569",    # Slate 600
            "primary_color": "#047857",  # Emerald 700 (darker for WCAG contrast AA)
            "primary_gradient": "#047857",
            "primary_text": "#ffffff",    # White text for dark background
            "hero_gradient": "#e6f4ea",
            "metric_value": "#047857",
            "shadow": "0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px 0 rgba(0, 0, 0, 0.03)",
            "timeline_border": "#d1fae5",
            "timeline_bg": "#ecfdf5"
        }
    },
    "Midnight Gold": {
        "dark": {
            "bg_color": "#0c0a09",      # Stone 950
            "sidebar_bg": "#1c1917",    # Stone 900
            "card_bg": "#292524",       # Stone 800
            "card_border": "#44403c",   # Stone 700
            "text_color": "#f5f5f4",    # Stone 100
            "text_muted": "#a8a29e",    # Stone 400
            "primary_color": "#fbbf24",  # Amber 400
            "primary_gradient": "#f59e0b",
            "primary_text": "#0c0a09",    # Dark text for light background
            "hero_gradient": "linear-gradient(135deg, #2b1f0d 0%, #4b3618 100%)",
            "metric_value": "#f59e0b",
            "shadow": "0 4px 6px -1px rgba(0, 0, 0, 0.2), 0 2px 4px -2px rgba(0, 0, 0, 0.2)",
            "timeline_border": "rgba(245, 158, 11, 0.25)",
            "timeline_bg": "rgba(245, 158, 11, 0.08)"
        },
        "light": {
            "bg_color": "#fafaf9",      # Stone 50
            "sidebar_bg": "#f5f5f4",    # Stone 100
            "card_bg": "#ffffff",       # Pure White
            "card_border": "#e7e5e4",   # Stone 200
            "text_color": "#1c1917",    # Stone 900
            "text_muted": "#57534e",    # Stone 600
            "primary_color": "#92400e",  # Amber 800 (darker for WCAG contrast AA)
            "primary_gradient": "#92400e",
            "primary_text": "#ffffff",    # White text for dark background
            "hero_gradient": "#fef3c7",
            "metric_value": "#92400e",
            "shadow": "0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px 0 rgba(0, 0, 0, 0.03)",
            "timeline_border": "#fde68a",
            "timeline_bg": "#fef3c7"
        }
    },
    "Oceanic Blue": {
        "dark": {
            "bg_color": "#090d16",      # Deep blue-grey
            "sidebar_bg": "#0f172a",    # Slate 900
            "card_bg": "#1e293b",       # Slate 800
            "card_border": "#334155",   # Slate 700
            "text_color": "#f8fafc",    # Slate 50
            "text_muted": "#94a3b8",    # Slate 400
            "primary_color": "#60a5fa",  # Blue 400
            "primary_gradient": "#3b82f6",
            "primary_text": "#090d16",    # Dark text for light background
            "hero_gradient": "linear-gradient(135deg, #0b2545 0%, #1d4ed8 100%)",
            "metric_value": "#3b82f6",
            "shadow": "0 4px 6px -1px rgba(0, 0, 0, 0.2), 0 2px 4px -2px rgba(0, 0, 0, 0.2)",
            "timeline_border": "rgba(59, 130, 246, 0.25)",
            "timeline_bg": "rgba(59, 130, 246, 0.08)"
        },
        "light": {
            "bg_color": "#f8fafc",      # Slate 50
            "sidebar_bg": "#f1f5f9",    # Slate 100
            "card_bg": "#ffffff",       # Pure White
            "card_border": "#e2e8f0",   # Slate 200
            "text_color": "#0f172a",    # Slate 900
            "text_muted": "#475569",    # Slate 600
            "primary_color": "#1d4ed8",  # Blue 700 (darker for WCAG contrast AA)
            "primary_gradient": "#1d4ed8",
            "primary_text": "#ffffff",    # White text for dark background
            "hero_gradient": "#dbeafe",
            "metric_value": "#1d4ed8",
            "shadow": "0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px 0 rgba(0, 0, 0, 0.03)",
            "timeline_border": "#bfdbfe",
            "timeline_bg": "#eff6ff"
        }
    }
}


def build_css(theme_name: str = "Emerald Forest", dark_mode: bool = True) -> str:
    """Compiles modern HSL Slate-based CSS matching Plantix styles."""
    theme = THEME_PALETTES.get(theme_name, THEME_PALETTES["Emerald Forest"])
    mode = "dark" if dark_mode else "light"
    vars_dict = theme[mode]

    # Text colors
    hero_text = "#ffffff" if dark_mode else vars_dict["primary_color"]

    css_code = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap');
    
    :root {{
        --bg-color: {vars_dict["bg_color"]};
        --sidebar-bg: {vars_dict["sidebar_bg"]};
        --card-bg: {vars_dict["card_bg"]};
        --card-border: {vars_dict["card_border"]};
        --text-color: {vars_dict["text_color"]};
        --text-muted: {vars_dict["text_muted"]};
        --primary-color: {vars_dict["primary_color"]};
        --primary-gradient: {vars_dict["primary_gradient"]};
        --primary-text: {vars_dict["primary_text"]};
        --hero-gradient: {vars_dict["hero_gradient"]};
        --metric-value: {vars_dict["metric_value"]};
        --shadow: {vars_dict["shadow"]};
        --timeline-border: {vars_dict["timeline_border"]};
        --timeline-bg: {vars_dict["timeline_bg"]};
    }}
    
    /* 1. Global Font and Layout Settings */
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    
    .stApp {{
        background-color: var(--bg-color) !important;
        color: var(--text-color) !important;
    }}
    
    .block-container {{
        padding: 1.5rem 2rem;
        max-width: 1200px;
    }}
    
    /* Align elements inside horizontal blocks to stretch equally in height */
    .stHorizontalBlock {{
        align-items: stretch !important;
    }}
    
    /* 2. Absolute Widget Overrides for Streamlit Forms & Expanders */
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, 
    .stApp p, .stApp li, .stApp label, .stApp [data-testid="stWidgetLabel"] p, 
    .stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stMarkdownContainer"] li {{
        color: var(--text-color) !important;
    }}
    
    .stApp caption, .stApp .stCaption, .stApp [data-testid="stCaptionContainer"] {{
        color: var(--text-muted) !important;
        font-size: 0.85rem !important;
    }}
    
    .streamlit-expanderHeader p, .streamlit-expanderHeader span {{
        color: var(--text-color) !important;
        font-weight: 600 !important;
    }}
    
    /* Streamlit Input Overrides (Light & Dark theme alignment) */
    .stTextInput input, .stSelectbox [data-baseweb="select"], .stTextArea textarea, .stNumberInput input {{
        color: var(--text-color) !important;
        background-color: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 8px !important;
    }}
    
    /* Dropdown Popover Lists (Light & Dark theme alignment with custom hover states) */
    div[data-baseweb="popover"] div, div[data-baseweb="popover"] li, div[role="listbox"] li, [data-baseweb="menu"] li {{
        background-color: var(--card-bg) !important;
        color: var(--text-color) !important;
        font-size: 0.9rem !important;
        padding: 8px 12px !important;
        transition: all 0.15s ease !important;
    }}
    
    div[data-baseweb="popover"] li:hover, div[role="listbox"] li:hover, [data-baseweb="menu"] li:hover {{
        background-color: var(--primary-color) !important;
        color: var(--primary-text) !important;
    }}
    
    div[data-baseweb="popover"] li[aria-selected="true"], div[role="listbox"] li[aria-selected="true"] {{
        background-color: var(--primary-color) !important;
        color: var(--primary-text) !important;
        font-weight: 600 !important;
    }}
    
    /* 3. Redesigned Hero Section (Plantix style) */
    .hero-banner {{
        background: var(--hero-gradient);
        border-radius: 12px;
        padding: 1.2rem 1.6rem;
        margin-bottom: 1.5rem;
        border: 1px solid var(--card-border);
        box-shadow: var(--shadow);
    }}
    
    .hero-title {{
        font-family: 'Outfit', sans-serif;
        font-size: 2rem;
        font-weight: 700;
        color: {hero_text} !important;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }}
    
    .hero-sub {{
        font-size: 0.95rem;
        color: var(--text-color) !important;
        opacity: 0.85;
        margin: 0.3rem 0 0 0;
    }}
    
    .hero-badge {{
        display: inline-block;
        background: { "rgba(255,255,255,0.08)" if dark_mode else "rgba(0,0,0,0.04)" };
        color: var(--text-color) !important;
        padding: 0.25rem 0.75rem;
        border-radius: 6px;
        font-size: 0.78rem;
        font-weight: 500;
        margin-top: 0.6rem;
        border: 1px solid var(--card-border);
    }}
    
    /* 4. Modern Flat Card Widgets */
    .metric-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 1.2rem;
        text-align: center;
        box-shadow: var(--shadow);
        transition: border-color 0.2s ease;
    }}
    
    .metric-card:hover {{
        border-color: var(--primary-color);
    }}
    
    .metric-value {{
        font-size: 2rem;
        font-weight: 700;
        font-family: 'Outfit', sans-serif;
        color: var(--primary-color);
        margin: 0;
    }}
    
    .metric-label {{
        color: var(--text-muted) !important;
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 0.3rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    .result-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.8rem 0;
        box-shadow: var(--shadow);
    }}
    
    /* Status Badges */
    .badge-disease {{
        background: #fee2e2;
        color: #991b1b !important;
        padding: 0.25rem 0.75rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
        border: 1px solid #fca5a5;
    }}
    
    .badge-healthy {{
        background: #d1fae5;
        color: #065f46 !important;
        padding: 0.25rem 0.75rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-block;
        border: 1px solid #6ee7b7;
    }}
    
    .disease-name {{
        font-family: 'Outfit', sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        color: var(--text-color) !important;
        margin: 0.6rem 0 0.2rem 0;
    }}
    
    .info-chip {{
        background: { "rgba(255,255,255,0.04)" if dark_mode else "#f1f5f9" };
        border: 1px solid var(--card-border);
        color: var(--text-color) !important;
        padding: 0.25rem 0.6rem;
        border-radius: 6px;
        font-size: 0.78rem;
        font-weight: 500;
        display: inline-block;
        margin: 0.15rem;
    }}
    
    .section-title {{
        font-size: 0.85rem;
        font-weight: 700;
        color: var(--primary-color) !important;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin: 1.2rem 0 0.6rem 0;
        padding-bottom: 0.3rem;
        border-bottom: 1px solid var(--card-border);
    }}
    
    /* Prescriptions & Remedies */
    .medicine-item {{
        background: var(--timeline-bg);
        border: 1px solid var(--timeline-border);
        border-radius: 8px;
        padding: 0.85rem 1rem;
        margin: 0.5rem 0;
    }}
    
    .medicine-name {{
        font-weight: 600;
        color: var(--primary-color) !important;
        font-size: 0.95rem;
    }}
    
    .medicine-detail {{
        font-size: 0.82rem;
        color: var(--text-muted) !important;
        margin-top: 0.2rem;
    }}
    
    .green-item {{
        background: var(--timeline-bg);
        border: 1px solid var(--timeline-border);
        border-radius: 8px;
        padding: 0.5rem 0.85rem;
        margin: 0.4rem 0;
        color: var(--text-color) !important;
        font-size: 0.88rem;
    }}
    
    .prev-item {{
        display: flex;
        gap: 0.6rem;
        align-items: flex-start;
        padding: 0.5rem 0;
        color: var(--text-color) !important;
        font-size: 0.88rem;
        border-bottom: 1px solid var(--card-border);
    }}
    
    .prev-num {{
        background: var(--primary-color);
        color: var(--primary-text) !important;
        min-width: 20px;
        height: 20px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.72rem;
        font-weight: 700;
        flex-shrink: 0;
    }}
    
    .red-item {{
        background: { "rgba(239, 68, 68, 0.08)" if dark_mode else "#fef2f2" };
        border: 1px solid { "rgba(239, 68, 68, 0.2)" if dark_mode else "#fee2e2" };
        border-radius: 8px;
        padding: 0.5rem 0.85rem;
        margin: 0.4rem 0;
        color: var(--text-color) !important;
        font-size: 0.88rem;
    }}
    
    /* Weather Widget */
    .weather-card {{
        background: { "rgba(30, 58, 138, 0.15)" if dark_mode else "#eff6ff" };
        border: 1px solid { "rgba(59, 130, 246, 0.25)" if dark_mode else "#bfdbfe" };
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin: 0.8rem 0;
        color: var(--text-color) !important;
    }}
    
    .alert-high {{
        background: { "rgba(239, 68, 68, 0.1)" if dark_mode else "#fef2f2" };
        border: 1px solid { "rgba(239, 68, 68, 0.25)" if dark_mode else "#fee2e2" };
        border-radius: 8px;
        padding: 0.85rem 1rem;
        margin: 0.45rem 0;
        color: { "#fca5a5" if dark_mode else "#b91c1c" } !important;
        font-size: 0.85rem;
        font-weight: 500;
    }}
    
    .conf-bar-bg {{
        background: { "rgba(255,255,255,0.06)" if dark_mode else "#f1f5f9" };
        border-radius: 8px;
        height: 8px;
        margin: 0.4rem 0;
        overflow: hidden;
        border: 1px solid var(--card-border);
    }}
    
    .conf-bar-fg {{
        height: 100%;
        border-radius: 8px;
        background: var(--primary-color);
    }}
    
    /* Library Cards */
    .lib-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 10px;
        padding: 0.9rem 1.1rem;
        margin: 0.4rem 0;
        box-shadow: var(--shadow);
        transition: border-color 0.2s ease;
    }}
    
    .lib-card:hover {{
        border-color: var(--primary-color);
    }}
    
    /* File Drag & Drop Box */
    .upload-box {{
        background: var(--card-bg);
        border: 2px dashed var(--primary-color);
        border-radius: 12px;
        padding: 1.8rem;
        text-align: center;
        margin: 0.8rem 0;
        box-shadow: var(--shadow);
    }}
    
    .status-pill {{
        display: inline-block;
        padding: 0.2rem 0.65rem;
        border-radius: 4px;
        font-size: 0.72rem;
        font-weight: 600;
        margin-right: 0.25rem;
        border: 1px solid var(--card-border);
    }}
    
    /* 5. Sidebar Overrides */
    section[data-testid="stSidebar"] {{
        background: var(--sidebar-bg) !important;
        border-right: 1px solid var(--card-border) !important;
    }}
    
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3, 
    section[data-testid="stSidebar"] h4, 
    section[data-testid="stSidebar"] h5, 
    section[data-testid="stSidebar"] h6, 
    section[data-testid="stSidebar"] p, 
    section[data-testid="stSidebar"] label, 
    section[data-testid="stSidebar"] li,
    section[data-testid="stSidebar"] span {{
        color: var(--text-color) !important;
    }}
    
    /* Modern buttons & selects overrides (Stripe Style with correct contrast text) */
    .stButton > button {{
        background: var(--primary-color) !important;
        color: var(--primary-text) !important;
        border: 1px solid var(--primary-color) !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        transition: all 0.2s ease !important;
        padding: 0.4rem 1.2rem !important;
        box-shadow: var(--shadow) !important;
    }}
    
    .stButton > button:hover {{
        opacity: 0.95 !important;
        background: var(--primary-gradient) !important;
        color: var(--primary-text) !important;
        transform: translateY(-1px);
    }}
    
    /* Streamlit Tabs */
    .stTabs [data-baseweb="tab-list"] {{
        background: transparent;
        gap: 0.4rem;
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background: var(--card-bg) !important;
        border-radius: 8px;
        color: var(--text-muted) !important;
        border: 1px solid var(--card-border) !important;
        padding: 0.35rem 0.85rem !important;
        font-weight: 500;
    }}
    
    .stTabs [aria-selected="true"] {{
        background: var(--primary-color) !important;
        color: var(--primary-text) !important;
        border-color: var(--primary-color) !important;
        font-weight: 600;
    }}
    
    .stTabs [aria-selected="true"] p, .stTabs [aria-selected="true"] span {{
        color: var(--primary-text) !important;
    }}
    
    .footer {{
        text-align: center;
        padding: 1.2rem;
        margin-top: 2rem;
        border-top: 1px solid var(--card-border);
        color: var(--text-muted) !important;
        font-size: 0.78rem;
    }}
    
    .quality-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.6rem 0;
        box-shadow: var(--shadow);
    }}
    
    .urgency-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.6rem 0;
        box-shadow: var(--shadow);
    }}
    
    .timeline-item {{
        display: flex;
        gap: 0.6rem;
        padding: 0.5rem 0;
        border-bottom: 1px solid var(--card-border);
        color: var(--text-color) !important;
        font-size: 0.88rem;
    }}
    
    .timeline-day {{
        min-width: 60px;
        font-weight: 700;
        color: var(--primary-color) !important;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    .timeline-action {{
        flex: 1;
        line-height: 1.4;
    }}
    
    .feature-pill {{
        display: inline-block;
        background: { "rgba(16, 185, 129, 0.08)" if dark_mode else "#f0fdf4" };
        border: 1px solid var(--card-border);
        color: var(--primary-color) !important;
        padding: 0.15rem 0.6rem;
        border-radius: 4px;
        font-size: 0.72rem;
        font-weight: 600;
        margin: 0.1rem 0.2rem 0.1rem 0;
    }}
    
    /* 6. MOBILE-FIRST RESPONSIVE COLUMN WRAPPING */
    @media (max-width: 768px) {{
        div[data-testid="column"], [data-testid="column"], .stColumn {{
            width: 100% !important;
            flex: 1 1 100% !important;
            margin-left: 0 !important;
            margin-right: 0 !important;
            margin-bottom: 1.2rem !important;
        }}
        .block-container {{
            padding: 1rem !important;
        }}
        .hero-banner {{
            padding: 1rem !important;
        }}
        .hero-title {{
            font-size: 1.6rem !important;
            flex-direction: column;
            align-items: flex-start;
        }}
        .result-card {{
            padding: 1rem !important;
        }}
        .disease-name {{
            font-size: 1.3rem !important;
        }}
        [data-testid="stSidebarUserContent"] {{
            padding: 1.5rem 1rem !important;
        }}
    }}
    </style>
    """
    return css_code


def inject_styles(theme_name: str = "Emerald Forest", dark_mode: bool = True) -> None:
    """Injects high-fidelity compiled CSS variables."""
    css = build_css(theme_name, dark_mode)
    st.markdown(css, unsafe_allow_html=True)
