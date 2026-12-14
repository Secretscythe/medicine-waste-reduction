"""Shared dark-neon UI styling, Coca-Cola-style top navigation bar, and disclaimer."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "bg": "#04060A",
    "surface": "#0B101A",
    "neon_cyan": "#00F0FF",
    "neon_green": "#00FF9D",
    "neon_purple": "#B86BFF",
    "text": "#F1F7FF",
}


def render_top_navbar(active: str = "Home", dark: bool = True) -> None:
    """Render a sleek dark-obsidian Coca-Cola-style horizontal top navbar and hide the sidebar."""
    bar_bg = "#060910"
    bar_border = "rgba(0, 240, 255, 0.2)"
    text_color = "#F1F7FF"
    hover_color = "#00F0FF"
    active_color = "#00FF9D"
    brand_accent = "#00F0FF"
    sub_color = "#93A7BF"

    st.html(
        f"""
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
        <style>
        html, body, [class*="css"], p, li, input, textarea, select, button {{
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }}
        h1, h2, h3, h4, [data-testid="stMetricValue"] {{
            font-family: 'Space Grotesk', 'Plus Jakarta Sans', sans-serif !important;
        }}
        [data-testid="stSidebar"],
        [data-testid="stSidebarNav"],
        [data-testid="collapsedControl"],
        button[kind="header"],
        [data-testid="stHeader"] {{
            display: none !important;
        }}
        div[data-testid="stHorizontalBlock"]:has(.med-nav-brand) {{
            background: {bar_bg};
            border-bottom: 1px solid {bar_border};
            padding: 0.72rem 2.2rem !important;
            align-items: center !important;
            position: sticky;
            top: 0;
            z-index: 999;
            margin: 0 !important;
        }}
        .med-nav-brand {{
            display: flex;
            align-items: baseline;
            gap: 6px;
            user-select: none;
            white-space: nowrap;
        }}
        .med-nav-brand .tiny {{
            font-size: 0.65rem;
            font-weight: 800;
            letter-spacing: 0.14em;
            color: {sub_color};
        }}
        .med-nav-brand .script {{
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 1.5rem;
            font-weight: 700;
            letter-spacing: -0.04em;
            color: {brand_accent};
            text-shadow: 0 0 14px rgba(0, 240, 255, 0.35);
        }}
        a[data-testid="stPageLink-NavLink"],
        a[data-testid="stPageLink-NavLink"] p,
        a[data-testid="stPageLink-NavLink"] span,
        a[data-testid="stPageLink-NavLink"] div {{
            color: {text_color} !important;
            background: transparent !important;
            border: none !important;
            font-size: 0.98rem !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            white-space: nowrap !important;
            opacity: 1 !important;
        }}
        a[data-testid="stPageLink-NavLink"] {{
            padding: 0.4rem 0.55rem !important;
            justify-content: center !important;
            border-radius: 8px !important;
            transition: color 0.18s ease, background 0.18s ease !important;
        }}
        a[data-testid="stPageLink-NavLink"]:hover,
        a[data-testid="stPageLink-NavLink"]:hover p,
        a[data-testid="stPageLink-NavLink"]:hover span {{
            color: {hover_color} !important;
        }}
        a[data-testid="stPageLink-NavLink"][aria-current="page"],
        a[data-testid="stPageLink-NavLink"][aria-current="page"] p,
        a[data-testid="stPageLink-NavLink"][aria-current="page"] span {{
            color: {active_color} !important;
            text-decoration: underline !important;
            text-underline-offset: 6px !important;
            text-decoration-thickness: 2.5px !important;
        }}
        </style>
        """
    )

    cols = st.columns([2.2, 0.9, 1.05, 1.35, 1.1, 1.2, 0.9], gap="small")
    with cols[0]:
        st.html(
            '<div class="med-nav-brand"><span class="tiny">THE&nbsp;</span>'
            '<span class="script">MedShare</span>'
            '<span class="tiny">&nbsp;PLATFORM</span></div>'
        )
    with cols[1]:
        st.page_link("app.py", label="Home")
    with cols[2]:
        st.page_link("pages/1_Donate.py", label="Donate  ›")
    with cols[3]:
        st.page_link("pages/2_NGO_Directory.py", label="NGO Directory  ›")
    with cols[4]:
        st.page_link("pages/3_Requests.py", label="Requests  ›")
    with cols[5]:
        st.page_link("pages/4_Dashboard.py", label="Dashboard  ›")
    with cols[6]:
        st.page_link("pages/5_Admin.py", label="Admin")


def apply_custom_theme() -> None:
    """Inject consistent dark-obsidian and neon styling across all interior pages."""
    st.html(
        """
        <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background-color: #04060A !important;
            color: #F1F7FF !important;
        }
        .block-container {
            padding-top: 0 !important;
            padding-bottom: 3rem;
            max-width: 100% !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
        }
        .block-container > div > div > div:not(:first-child) {
            max-width: 1180px;
            margin-left: auto;
            margin-right: auto;
            padding-left: 1.5rem;
            padding-right: 1.5rem;
        }
        h1, h2, h3 {
            color: #FFFFFF !important;
            letter-spacing: -0.02em;
        }
        h1 {
            margin-top: 1.25rem !important;
        }
        div[data-testid="stMetric"] {
            background: rgba(11, 16, 26, 0.92) !important;
            border: 1px solid rgba(0, 240, 255, 0.22) !important;
            border-left: 4px solid #00FF9D !important;
            border-radius: 14px !important;
            padding: 1rem 1.15rem !important;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
        }
        div[data-testid="stMetricLabel"] {
            color: #93A7BF !important;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #00FF9D !important;
        }
        div[data-testid="stMetricDelta"] {
            color: #B86BFF !important;
        }
        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            background: linear-gradient(90deg, #00FF9D, #00F0FF) !important;
            color: #04060A !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 800 !important;
            padding: 0.55rem 1.25rem !important;
            box-shadow: 0 0 18px rgba(0, 255, 157, 0.25);
        }
        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            opacity: 0.92;
            box-shadow: 0 0 24px rgba(0, 240, 255, 0.45);
        }
        .stButton > button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.06) !important;
            color: #F1F7FF !important;
            border: 1px solid rgba(255, 255, 255, 0.16) !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
        }
        div[data-testid="stForm"] {
            background: rgba(11, 16, 26, 0.78) !important;
            border: 1px solid rgba(0, 240, 255, 0.16) !important;
            border-radius: 16px !important;
            padding: 1.25rem !important;
        }
        .med-card {
            background: rgba(11, 16, 26, 0.92);
            border: 1px solid rgba(0, 240, 255, 0.18);
            border-radius: 16px;
            padding: 1.2rem 1.35rem;
            margin-bottom: 0.9rem;
            color: #E2EEFA;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
        }
        .med-card-accent {
            border-top: 3px solid #B86BFF;
        }
        .pill {
            display: inline-block;
            padding: 0.22rem 0.68rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-right: 0.35rem;
            margin-bottom: 0.25rem;
        }
        .pill-green { background: rgba(0, 255, 157, 0.15); color: #00FF9D; border: 1px solid rgba(0, 255, 157, 0.4); }
        .pill-amber { background: rgba(245, 158, 11, 0.16); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.4); }
        .pill-red { background: rgba(255, 77, 109, 0.16); color: #FF6B86; border: 1px solid rgba(255, 77, 109, 0.45); }
        .pill-lavender { background: rgba(184, 107, 255, 0.16); color: #D8B4FE; border: 1px solid rgba(184, 107, 255, 0.45); }
        .pill-blue { background: rgba(0, 240, 255, 0.14); color: #00F0FF; border: 1px solid rgba(0, 240, 255, 0.4); }
        .pill-gray { background: rgba(148, 163, 184, 0.15); color: #CBD5E1; border: 1px solid rgba(148, 163, 184, 0.35); }
        .disclaimer-box {
            margin-top: 2.5rem;
            padding: 1rem 1.25rem;
            border-radius: 12px;
            background: rgba(13, 19, 32, 0.92);
            border: 1px solid rgba(184, 107, 255, 0.32);
            border-left: 4px solid #B86BFF;
            color: #B8CAE0;
            font-size: 0.88rem;
            line-height: 1.55;
        }
        </style>
        """
    )


def expiry_pill_html(band: str, label: str) -> str:
    cls = {
        "Green": "pill-green",
        "Amber": "pill-amber",
        "Red": "pill-red",
        "Expired": "pill-red",
    }.get(band, "pill-gray")
    return f'<span class="pill {cls}">{label}</span>'


def status_pill_html(status: str) -> str:
    cls = {
        "Listed": "pill-blue",
        "Pending": "pill-amber",
        "Requested": "pill-lavender",
        "Accepted": "pill-green",
        "Completed": "pill-green",
        "Approved": "pill-green",
        "Declined": "pill-red",
        "Cancelled": "pill-gray",
        "Expired": "pill-red",
        "Rejected": "pill-red",
    }.get(status, "pill-gray")
    return f'<span class="pill {cls}">{status}</span>'


def render_disclaimer() -> None:
    st.html(
        """
        <div class="disclaimer-box">
            <strong>Safety &amp; Legal Disclaimer:</strong>
            This platform connects donors with verified charitable organizations and does <em>not</em> provide medical
            advice or guarantee that any listed medicine will be accepted. Medicine donation laws vary by region;
            only unopened, factory-sealed, in-date medicines in original packaging are eligible. Controlled substances,
            refrigerated items, and tampered or expired products are strictly excluded. Donor contact details are kept
            private and never shown publicly.
        </div>
        """
    )
