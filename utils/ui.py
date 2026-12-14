"""Shared pitch-black neon-tube UI styling in Light Blue (#BFE3F5), Dark/Neon Green (#14532D / #22C55E), and Lavender (#B7A6E8)."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "bg": "#000000",
    "light_blue": "#BFE3F5",
    "dark_green": "#14532D",
    "neon_green": "#22C55E",
    "lavender": "#B7A6E8",
    "text": "#F7FBFD",
}


def render_top_navbar(active: str = "Home", dark: bool = True) -> None:
    """Render a pitch-black Coca-Cola-style top navbar with Light Blue, Green & Lavender neon glow."""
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
            background: #000000;
            border-bottom: 1px solid rgba(183, 166, 232, 0.35);
            box-shadow: 0 4px 24px rgba(183, 166, 232, 0.16), 0 1px 0 rgba(191, 227, 245, 0.25);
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
            color: #9BB6C7;
        }
        .med-nav-brand .script {
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 1.55rem;
            font-weight: 700;
            letter-spacing: -0.04em;
            color: #BFE3F5;
            text-shadow: 0 0 10px rgba(191, 227, 245, 0.8), 0 0 24px rgba(183, 166, 232, 0.55);
        }
        a[data-testid="stPageLink-NavLink"],
        a[data-testid="stPageLink-NavLink"] p,
        a[data-testid="stPageLink-NavLink"] span,
        a[data-testid="stPageLink-NavLink"] div {
            color: #F7FBFD !important;
            background: transparent !important;
            border: none !important;
            font-size: 0.98rem !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            white-space: nowrap !important;
            opacity: 1 !important;
        }
        a[data-testid="stPageLink-NavLink"] {
            padding: 0.4rem 0.55rem !important;
            justify-content: center !important;
            border-radius: 8px !important;
            transition: all 0.2s ease !important;
        }
        a[data-testid="stPageLink-NavLink"]:hover,
        a[data-testid="stPageLink-NavLink"]:hover p,
        a[data-testid="stPageLink-NavLink"]:hover span {
            color: #B7A6E8 !important;
            text-shadow: 0 0 12px rgba(183, 166, 232, 0.85) !important;
        }
        a[data-testid="stPageLink-NavLink"][aria-current="page"],
        a[data-testid="stPageLink-NavLink"][aria-current="page"] p,
        a[data-testid="stPageLink-NavLink"][aria-current="page"] span {
            color: #BFE3F5 !important;
            text-shadow: 0 0 12px rgba(191, 227, 245, 0.85) !important;
            text-decoration: underline !important;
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
    """Inject pitch-black neon-tube glow styling in Light Blue, Green, and Lavender."""
    st.html(
        """
        <style>
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background-color: #000000 !important;
            color: #F7FBFD !important;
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
            color: #F7FBFD !important;
            letter-spacing: -0.02em;
            text-shadow: 0 0 18px rgba(191, 227, 245, 0.28);
        }
        h1 { margin-top: 1.25rem !important; }
        /* Neon glass-tube metric cards */
        div[data-testid="stMetric"] {
            background: #040609 !important;
            border: 1.5px solid rgba(183, 166, 232, 0.55) !important;
            border-radius: 16px !important;
            padding: 1rem 1.2rem !important;
            box-shadow:
                0 0 18px rgba(183, 166, 232, 0.22),
                inset 0 0 14px rgba(191, 227, 245, 0.08) !important;
        }
        div[data-testid="stMetricLabel"] {
            color: #BFE3F5 !important;
            font-weight: 600;
        }
        div[data-testid="stMetricValue"] {
            color: #4ADE80 !important;
            text-shadow: 0 0 14px rgba(34, 197, 94, 0.55);
        }
        div[data-testid="stMetricDelta"] {
            color: #B7A6E8 !important;
        }
        /* Neon emerald / light-blue glowing primary buttons */
        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            background: linear-gradient(135deg, #14532D 0%, #22C55E 55%, #BFE3F5 100%) !important;
            color: #000000 !important;
            border: 1px solid #BFE3F5 !important;
            border-radius: 12px !important;
            font-weight: 800 !important;
            padding: 0.55rem 1.3rem !important;
            box-shadow: 0 0 18px rgba(34, 197, 94, 0.45), 0 0 32px rgba(191, 227, 245, 0.22) !important;
        }
        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            box-shadow: 0 0 26px rgba(191, 227, 245, 0.65), 0 0 40px rgba(183, 166, 232, 0.35) !important;
        }
        .stButton > button[kind="secondary"] {
            background: #06090F !important;
            color: #BFE3F5 !important;
            border: 1.5px solid rgba(183, 166, 232, 0.5) !important;
            border-radius: 12px !important;
            font-weight: 700 !important;
            box-shadow: 0 0 12px rgba(183, 166, 232, 0.18) !important;
        }
        div[data-testid="stForm"] {
            background: #040609 !important;
            border: 1.5px solid rgba(191, 227, 245, 0.35) !important;
            border-radius: 18px !important;
            padding: 1.3rem !important;
            box-shadow: 0 0 24px rgba(191, 227, 245, 0.12), inset 0 0 16px rgba(183, 166, 232, 0.06) !important;
        }
        .med-card {
            background: #040609;
            border: 1.5px solid rgba(191, 227, 245, 0.38);
            border-radius: 18px;
            padding: 1.25rem 1.4rem;
            margin-bottom: 1rem;
            color: #F7FBFD;
            box-shadow:
                0 0 20px rgba(191, 227, 245, 0.14),
                0 0 34px rgba(183, 166, 232, 0.10),
                inset 0 0 12px rgba(191, 227, 245, 0.05);
        }
        .med-card-accent {
            border-color: rgba(183, 166, 232, 0.68);
            box-shadow:
                0 0 22px rgba(183, 166, 232, 0.25),
                inset 0 0 14px rgba(183, 166, 232, 0.09);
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
        .pill-green { background: rgba(20, 83, 45, 0.45); color: #4ADE80; border: 1px solid #22C55E; box-shadow: 0 0 10px rgba(34, 197, 94, 0.35); }
        .pill-amber { background: rgba(180, 83, 9, 0.32); color: #FCD34D; border: 1px solid #F59E0B; box-shadow: 0 0 10px rgba(245, 158, 11, 0.3); }
        .pill-red { background: rgba(153, 27, 27, 0.35); color: #FDA4AF; border: 1px solid #F43F5E; box-shadow: 0 0 10px rgba(244, 63, 94, 0.35); }
        .pill-lavender { background: rgba(183, 166, 232, 0.18); color: #DDD6FE; border: 1px solid #B7A6E8; box-shadow: 0 0 12px rgba(183, 166, 232, 0.4); }
        .pill-blue { background: rgba(191, 227, 245, 0.16); color: #BFE3F5; border: 1px solid #BFE3F5; box-shadow: 0 0 12px rgba(191, 227, 245, 0.38); }
        .pill-gray { background: rgba(148, 163, 184, 0.16); color: #CBD5E1; border: 1px solid rgba(148, 163, 184, 0.45); }
        .disclaimer-box {
            margin-top: 2.5rem;
            padding: 1rem 1.25rem;
            border-radius: 14px;
            background: #040609;
            border: 1.5px solid rgba(183, 166, 232, 0.5);
            box-shadow: 0 0 20px rgba(183, 166, 232, 0.16);
            color: #C8DCE8;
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
