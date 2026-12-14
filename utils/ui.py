"""Shared UI styling, Coca-Cola-style top navigation bar, and disclaimer."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "light_blue": "#BFE3F5",
    "dark_green": "#14532D",
    "lavender": "#B7A6E8",
    "text": "#0F1F17",
    "surface": "#F7FBFD",
}


def render_top_navbar(active: str = "Home", dark: bool = False) -> None:
    """Render a clean horizontal Coca-Cola-style top navigation bar and hide the sidebar."""
    if dark:
        bar_bg = "#060910"
        bar_border = "rgba(0, 240, 255, 0.18)"
        text_color = "#F1F7FF"
        hover_color = "#00F0FF"
        active_color = "#00FF9D"
        brand_accent = "#00F0FF"
        sub_color = "#93A7BF"
    else:
        bar_bg = "#FFFFFF"
        bar_border = "#E5E7EB"
        text_color = "#0F1F17"
        hover_color = "#14532D"
        active_color = "#14532D"
        brand_accent = "#14532D"
        sub_color = "#4B5563"

    st.markdown(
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
        /* Completely hide Streamlit's default left sidebar & hamburger */
        [data-testid="stSidebar"],
        [data-testid="stSidebarNav"],
        [data-testid="collapsedControl"],
        button[kind="header"] {{
            display: none !important;
        }}
        [data-testid="stHeader"] {{
            display: none !important;
        }}

        /* Top horizontal navbar container */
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
        }}

        /* Style st.page_link items inside the navbar */
        div[data-testid="stHorizontalBlock"]:has(.med-nav-brand) a[data-testid="stPageLink-NavLink"] {{
            background: transparent !important;
            border: none !important;
            padding: 0.35rem 0.4rem !important;
            justify-content: center !important;
            transition: color 0.18s ease, transform 0.15s ease !important;
        }}
        div[data-testid="stHorizontalBlock"]:has(.med-nav-brand) a[data-testid="stPageLink-NavLink"] p {{
            color: {text_color} !important;
            font-size: 0.96rem !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            white-space: nowrap !important;
        }}
        div[data-testid="stHorizontalBlock"]:has(.med-nav-brand) a[data-testid="stPageLink-NavLink"]:hover p {{
            color: {hover_color} !important;
        }}
        div[data-testid="stHorizontalBlock"]:has(.med-nav-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] p {{
            color: {active_color} !important;
            text-decoration: underline;
            text-underline-offset: 6px;
            text-decoration-thickness: 2.5px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns([2.2, 0.9, 1.05, 1.35, 1.1, 1.2, 0.9], gap="small")
    with cols[0]:
        st.markdown(
            '<div class="med-nav-brand"><span class="tiny">THE</span>'
            '<span class="script">MedShare</span>'
            '<span class="tiny">PLATFORM</span></div>',
            unsafe_allow_html=True,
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
    """Inject consistent calm health-service styling across interior pages."""
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 0 !important;
            padding-bottom: 3rem;
            max-width: 100% !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
        }
        /* Keep interior page content nicely centered below the full-width top navbar */
        .block-container > div > div > div:not(:first-child) {
            max-width: 1180px;
            margin-left: auto;
            margin-right: auto;
            padding-left: 1.5rem;
            padding-right: 1.5rem;
        }
        h1, h2, h3 {
            color: #14532D !important;
            letter-spacing: -0.02em;
        }
        div[data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #D6ECF8;
            border-left: 5px solid #14532D;
            border-radius: 14px;
            padding: 1rem 1.15rem;
            box-shadow: 0 4px 14px rgba(15, 31, 23, 0.05);
        }
        div[data-testid="stMetricLabel"] {
            color: #365245 !important;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #14532D !important;
        }
        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            background-color: #14532D !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
            padding: 0.55rem 1.25rem !important;
        }
        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            background-color: #0F3F22 !important;
        }
        .med-card {
            background: #FFFFFF;
            border: 1px solid #D6ECF8;
            border-radius: 16px;
            padding: 1.2rem 1.35rem;
            margin-bottom: 0.9rem;
            box-shadow: 0 4px 16px rgba(20, 83, 45, 0.05);
        }
        .med-card-accent {
            border-top: 4px solid #B7A6E8;
        }
        .pill {
            display: inline-block;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-right: 0.35rem;
            margin-bottom: 0.25rem;
        }
        .pill-green { background: #DCFCE7; color: #14532D; }
        .pill-amber { background: #FEF3C7; color: #92400E; }
        .pill-red { background: #FEE2E2; color: #991B1B; }
        .pill-lavender { background: #EDE8FB; color: #4C3585; }
        .pill-blue { background: #E0F2FE; color: #0C4A6E; }
        .pill-gray { background: #E5E7EB; color: #374151; }

        .disclaimer-box {
            margin-top: 2.5rem;
            padding: 1rem 1.25rem;
            border-radius: 12px;
            background: #EAF5FC;
            border-left: 4px solid #B7A6E8;
            color: #0F1F17;
            font-size: 0.88rem;
            line-height: 1.5;
        }
        </style>
        """,
        unsafe_allow_html=True,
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
    st.markdown(
        """
        <div class="disclaimer-box">
            <strong>Safety &amp; Legal Disclaimer:</strong>
            This platform connects donors with verified charitable organizations and does <em>not</em> provide medical
            advice or guarantee that any listed medicine will be accepted. Medicine donation laws vary by region;
            only unopened, factory-sealed, in-date medicines in original packaging are eligible. Controlled substances,
            refrigerated items, and tampered or expired products are strictly excluded. Donor contact details are kept
            private and never shown publicly.
        </div>
        """,
        unsafe_allow_html=True,
    )
