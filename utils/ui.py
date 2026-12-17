"""Shared light botanical & sky UI styling matching scroll_story_gsap.html (#F7FBFD, #BFE3F5, #14532D, #B7A6E8, #0F1F17)."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "bg": "#F7FBFD",
    "sky_tint": "#EAF6FC",
    "light_blue": "#BFE3F5",
    "dark_green": "#14532D",
    "forest_hover": "#1F7A46",
    "lavender": "#B7A6E8",
    "plum": "#4A3D8F",
    "text": "#0F1F17",
    "muted": "#3B4650",
}


def render_top_navbar(active: str = "Home", dark: bool = False) -> None:
    """Render a frosted ice-white top navbar matching the MedLoop GSAP animation palette."""
    st.html(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
        <style>
        html, body, [class*="css"], p, li, input, textarea, select, button {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }
        h1, h2, h3, h4, [data-testid="stMetricValue"] {
            font-family: 'Space Grotesk', 'Plus Jakarta Sans', sans-serif !important;
        }
        [data-testid="stSidebar"],
        [data-testid="stSidebarNav"],
        [data-testid="collapsedControl"],
        button[kind="header"],
        [data-testid="stHeader"] {
            display: none !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.med-nav-brand) {
            background: rgba(247, 251, 253, 0.94);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-bottom: 1.5px solid rgba(183, 166, 232, 0.55);
            box-shadow: 0 4px 20px rgba(20, 83, 45, 0.06);
            padding: 0.75rem 2.2rem !important;
            align-items: center !important;
            position: sticky;
            top: 0;
            z-index: 999;
            margin: 0 !important;
        }
        .med-nav-brand {
            display: flex;
            align-items: baseline;
            gap: 6px;
            user-select: none;
            white-space: nowrap;
        }
        .med-nav-brand .tiny {
            font-size: 0.65rem;
            font-weight: 800;
            letter-spacing: 0.14em;
            color: #4A3D8F;
        }
        .med-nav-brand .script {
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 1.55rem;
            font-weight: 700;
            letter-spacing: -0.04em;
            color: #14532D;
        }
        a[data-testid="stPageLink-NavLink"],
        a[data-testid="stPageLink-NavLink"] p,
        a[data-testid="stPageLink-NavLink"] span,
        a[data-testid="stPageLink-NavLink"] div {
            color: #0F1F17 !important;
            background: transparent !important;
            border: none !important;
            font-size: 0.95rem !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            white-space: nowrap !important;
            opacity: 1 !important;
        }
        a[data-testid="stPageLink-NavLink"] {
            padding: 0.4rem 0.55rem !important;
            justify-content: center !important;
            border-radius: 10px !important;
            transition: all 0.2s ease !important;
        }
        a[data-testid="stPageLink-NavLink"]:hover {
            background: #EAF6FC !important;
        }
        a[data-testid="stPageLink-NavLink"]:hover,
        a[data-testid="stPageLink-NavLink"]:hover p,
        a[data-testid="stPageLink-NavLink"]:hover span {
            color: #4A3D8F !important;
        }
        a[data-testid="stPageLink-NavLink"][aria-current="page"] {
            background: rgba(191, 227, 245, 0.45) !important;
        }
        a[data-testid="stPageLink-NavLink"][aria-current="page"],
        a[data-testid="stPageLink-NavLink"][aria-current="page"] p,
        a[data-testid="stPageLink-NavLink"][aria-current="page"] span {
            color: #14532D !important;
            text-decoration: underline !important;
            text-decoration-color: #B7A6E8 !important;
            text-underline-offset: 6px !important;
            text-decoration-thickness: 2.5px !important;
        }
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
    """Inject cohesive light ice-blue, forest-green, and lavender styling matching scroll_story_gsap.html."""
    st.html(
        """
        <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background: linear-gradient(180deg, #F7FBFD 0%, #EEF7FC 55%, #F7FBFD 100%) !important;
            color: #0F1F17 !important;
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
            color: #14532D !important;
            letter-spacing: -0.02em;
        }
        h1 { margin-top: 1.25rem !important; }
        /* Clean frosted metric cards */
        div[data-testid="stMetric"] {
            background: #FFFFFF !important;
            border: 1.5px solid #B7A6E8 !important;
            border-radius: 18px !important;
            padding: 1rem 1.2rem !important;
            box-shadow: 0 10px 26px rgba(20, 83, 45, 0.07) !important;
        }
        div[data-testid="stMetricLabel"] {
            color: #3B4650 !important;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #14532D !important;
        }
        div[data-testid="stMetricDelta"] {
            color: #4A3D8F !important;
        }
        /* Forest green primary buttons matching scroll_story_gsap.html */
        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            background: #14532D !important;
            color: #FFFFFF !important;
            border: 1.5px solid #14532D !important;
            border-radius: 12px !important;
            font-weight: 700 !important;
            padding: 0.55rem 1.3rem !important;
            box-shadow: 0 6px 18px rgba(20, 83, 45, 0.22) !important;
            transition: all 0.2s ease !important;
        }
        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            background: #1F7A46 !important;
            border-color: #1F7A46 !important;
            box-shadow: 0 8px 22px rgba(20, 83, 45, 0.3) !important;
        }
        .stButton > button[kind="secondary"] {
            background: #EAF6FC !important;
            color: #14532D !important;
            border: 1.5px solid #B7A6E8 !important;
            border-radius: 12px !important;
            font-weight: 700 !important;
            box-shadow: 0 4px 12px rgba(74, 61, 143, 0.08) !important;
        }
        .stButton > button[kind="secondary"]:hover {
            background: #BFE3F5 !important;
            color: #0F1F17 !important;
        }
        div[data-testid="stForm"] {
            background: #FFFFFF !important;
            border: 1.5px solid #BFE3F5 !important;
            border-radius: 20px !important;
            padding: 1.35rem !important;
            box-shadow: 0 12px 30px rgba(20, 83, 45, 0.08) !important;
        }
        .med-card {
            background: rgba(255, 255, 255, 0.94);
            border: 1.5px solid #BFE3F5;
            border-radius: 20px;
            padding: 1.25rem 1.4rem;
            margin-bottom: 1rem;
            color: #0F1F17;
            box-shadow: 0 10px 26px rgba(20, 83, 45, 0.07);
        }
        .med-card-accent {
            background: linear-gradient(145deg, #FFFFFF 0%, #F4F9FD 100%);
            border-color: #B7A6E8;
            box-shadow: 0 12px 28px rgba(74, 61, 143, 0.10);
        }
        .pill {
            display: inline-block;
            padding: 0.22rem 0.72rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-right: 0.35rem;
            margin-bottom: 0.25rem;
        }
        .pill-green { background: #DCFCE7; color: #14532D; border: 1px solid #86EFAC; }
        .pill-amber { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }
        .pill-red { background: #FFE4E6; color: #9F1239; border: 1px solid #FDA4AF; }
        .pill-lavender { background: #EDE9FE; color: #4A3D8F; border: 1px solid #B7A6E8; }
        .pill-blue { background: #E0F2FE; color: #0C4A6E; border: 1px solid #BFE3F5; }
        .pill-gray { background: #F1F5F9; color: #475569; border: 1px solid #CBD5E1; }
        .disclaimer-box {
            margin-top: 2.5rem;
            padding: 1rem 1.25rem;
            border-radius: 16px;
            background: #EAF6FC;
            border: 1.5px solid #B7A6E8;
            box-shadow: 0 6px 18px rgba(74, 61, 143, 0.08);
            color: #3B4650;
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
