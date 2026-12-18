"""Shared v2 UI styling matching the Medicine Waste Reduction mockups."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, logout_user

# Exact v2 palette from Section 7
PALETTE = {
    "light_blue": "#BFE3F5",
    "dark_green": "#14532D",
    "lavender": "#B7A6E8",
    "text": "#0F1F17",
    "surface": "#F7FBFD",
    "border": "#6B8A78",
}


def apply_v2_theme() -> None:
    """Inject Inter typography and exact v2 mockup styling (calm, clean, high-contrast)."""
    st.html(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
        <style>
        html, body, [class*="css"], p, li, input, textarea, select, button {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
        }
        html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background-color: #F7FBFD !important;
            color: #0F1F17 !important;
        }
        [data-testid="stSidebar"],
        [data-testid="stSidebarNav"],
        [data-testid="collapsedControl"],
        button[kind="header"],
        [data-testid="stHeader"] {
            display: none !important;
        }
        .block-container {
            padding-top: 0 !important;
            padding-bottom: 3rem !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
            max-width: 100% !important;
        }
        /* Center interior content below the full-width dark green top bar */
        .block-container > div > div > div:not(:first-child) {
            max-width: 1180px;
            margin-left: auto;
            margin-right: auto;
            padding-left: 2rem;
            padding-right: 2rem;
        }
        /* Solid Dark Green Top Bar (#14532D) matching all 5 mockups */
        div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {
            background-color: #14532D !important;
            padding: 0.72rem 2.2rem !important;
            align-items: center !important;
            position: sticky;
            top: 0;
            z-index: 999;
            margin: 0 !important;
            max-width: 100% !important;
        }
        .mwr-topbar-brand {
            color: #FFFFFF !important;
            font-size: 1.05rem;
            font-weight: 700;
            letter-spacing: -0.01em;
            white-space: nowrap;
        }
        .mwr-role-label {
            color: #E2F3EA !important;
            font-size: 0.9rem;
            font-weight: 500;
            text-align: right;
            white-space: nowrap;
        }
        div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"],
        div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] p,
        div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] span {
            color: #FFFFFF !important;
            background: transparent !important;
            border: none !important;
            font-size: 0.92rem !important;
            font-weight: 500 !important;
            white-space: nowrap !important;
            padding: 0.25rem 0.35rem !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"]:hover p {
            color: #BFE3F5 !important;
        }
        div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] p {
            font-weight: 700 !important;
            text-decoration: underline !important;
            text-underline-offset: 5px !important;
        }
        /* Typography */
        h1, h2, h3 {
            color: #0F1F17 !important;
            font-weight: 800 !important;
            letter-spacing: -0.02em;
        }
        /* Inputs: 44px tall, 1px #6B8A78 border, 13px semibold label */
        .stTextInput label p, .stNumberInput label p, .stSelectbox label p, .stDateInput label p, .stTextArea label p {
            font-size: 13px !important;
            font-weight: 600 !important;
            color: #0F1F17 !important;
        }
        .stTextInput input, .stNumberInput input, .stDateInput input {
            min-height: 44px !important;
            background: #FFFFFF !important;
            border: 1px solid #6B8A78 !important;
            border-radius: 8px !important;
            color: #0F1F17 !important;
        }
        /* Primary buttons: 46px tall, 8px corners, solid dark green */
        .stButton > button[kind="primary"], .stFormSubmitButton > button {
            min-height: 46px !important;
            background-color: #14532D !important;
            color: #FFFFFF !important;
            border: 2px solid #14532D !important;
            border-radius: 8px !important;
            font-weight: 700 !important;
            font-size: 0.95rem !important;
            padding: 0 1.4rem !important;
        }
        .stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
            background-color: #0E3D20 !important;
            border-color: #0E3D20 !important;
        }
        /* Secondary buttons: white with 2px dark green border */
        .stButton > button[kind="secondary"] {
            min-height: 46px !important;
            background-color: #FFFFFF !important;
            color: #14532D !important;
            border: 2px solid #14532D !important;
            border-radius: 8px !important;
            font-weight: 700 !important;
            font-size: 0.95rem !important;
            padding: 0 1.4rem !important;
        }
        .stButton > button[kind="secondary"]:hover {
            background-color: #EDF7F1 !important;
        }
        /* Dashed dark green photo upload boxes matching Mockups 3, 4 & 5 */
        .photo-drop-box {
            background: #FFFFFF;
            border: 2px dashed #14532D;
            border-radius: 12px;
            padding: 1.8rem 1rem;
            text-align: center;
            color: #0F1F17;
            min-height: 170px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 8px;
            margin-bottom: 0.5rem;
        }
        .photo-drop-box .cam-icon {
            color: #14532D;
            font-size: 1.75rem;
            line-height: 1;
        }
        /* Info banners & cards */
        .lavender-banner {
            background: #B7A6E8;
            color: #0F1F17;
            border-radius: 10px;
            padding: 1rem 1.2rem;
            font-size: 0.92rem;
            line-height: 1.5;
            margin: 0.9rem 0;
        }
        .lightblue-banner {
            background: #BFE3F5;
            color: #0F1F17;
            border-radius: 10px;
            padding: 1.1rem 1.25rem;
            font-size: 0.92rem;
            line-height: 1.55;
        }
        .v2-card {
            background: #FFFFFF;
            border: 1px solid #6B8A78;
            border-radius: 10px;
            padding: 1.1rem 1.25rem;
            margin-bottom: 0.85rem;
        }
        .v2-card-active {
            background: #B7A6E8;
            border: 1px solid #7C68B8;
            border-radius: 10px;
            padding: 1.1rem 1.25rem;
            margin-bottom: 0.85rem;
        }
        /* Status pills: fully rounded, lavender for pending, light blue for neutral */
        .v2-pill {
            display: inline-block;
            padding: 0.3rem 0.9rem;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 700;
            margin-right: 0.4rem;
            color: #0F1F17;
        }
        .pill-lavender { background: #B7A6E8; }
        .pill-lightblue { background: #BFE3F5; }
        .pill-green { background: #DCFCE7; color: #14532D; }
        .pill-red { background: #FEE2E2; color: #991B1B; }
        /* Metric tiles */
        div[data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #6B8A78;
            border-top: 4px solid #14532D;
            border-radius: 12px;
            padding: 1rem 1.15rem;
        }
        div[data-testid="stMetricValue"] { color: #14532D !important; }
        .disclaimer-box {
            margin-top: 2.5rem;
            padding: 0.95rem 1.2rem;
            border-radius: 10px;
            background: #EAF5FC;
            border-left: 4px solid #14532D;
            color: #0F1F17;
            font-size: 0.85rem;
            line-height: 1.5;
        }
        </style>
        """
    )


def render_topbar(right_status: str | None = None) -> None:
    """Render the solid dark-green (#14532D) Medicine Waste Reduction top bar."""
    user = get_current_user()

    if user is None:
        cols = st.columns([2.6, 0.95, 0.75, 0.7, 0.9, 0.75], gap="small")
        with cols[0]:
            st.html('<div class="mwr-topbar-brand">Medicine Waste Reduction</div>')
        with cols[1]:
            st.page_link("app.py", label="How it works")
        with cols[2]:
            st.page_link("pages/1_Donate.py", label="Donate")
        with cols[3]:
            st.page_link("pages/2_Buy.py", label="Buy")
        with cols[4]:
            st.page_link("pages/4_Dashboard.py", label="Dashboard")
        with cols[5]:
            st.page_link("pages/0_Login.py", label="Log in")
    else:
        role = user["role"]
        if role == "admin":
            cols = st.columns([2.4, 0.95, 1.0, 0.9, 1.35, 0.7], gap="small")
            with cols[0]:
                st.html('<div class="mwr-topbar-brand">Medicine Waste Reduction</div>')
            with cols[1]:
                st.page_link("app.py", label="How it works")
            with cols[2]:
                st.page_link("pages/5_Admin.py", label="Review queue")
            with cols[3]:
                st.page_link("pages/4_Dashboard.py", label="Dashboard")
            with cols[4]:
                st.html(f'<div class="mwr-role-label">{right_status or "Admin: review queue"}</div>')
            with cols[5]:
                if st.button("Log out", key="nav_logout_admin"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")
        elif role == "driver":
            cols = st.columns([2.1, 0.9, 0.7, 0.6, 0.95, 0.95, 1.15, 0.7], gap="small")
            with cols[0]:
                st.html('<div class="mwr-topbar-brand">Medicine Waste Reduction</div>')
            with cols[1]:
                st.page_link("app.py", label="How it works")
            with cols[2]:
                st.page_link("pages/1_Donate.py", label="Donate")
            with cols[3]:
                st.page_link("pages/2_Buy.py", label="Buy")
            with cols[4]:
                st.page_link("pages/3_My_Orders.py", label="My Orders")
            with cols[5]:
                st.page_link("pages/6_Driver.py", label="Pickup check")
            with cols[6]:
                st.html(f'<div class="mwr-role-label">{right_status or "Signed in as Driver"}</div>')
            with cols[7]:
                if st.button("Log out", key="nav_logout_driver"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")
        else:
            cols = st.columns([2.2, 0.95, 0.75, 0.65, 0.95, 0.9, 1.15, 0.7], gap="small")
            with cols[0]:
                st.html('<div class="mwr-topbar-brand">Medicine Waste Reduction</div>')
            with cols[1]:
                st.page_link("app.py", label="How it works")
            with cols[2]:
                st.page_link("pages/1_Donate.py", label="Donate")
            with cols[3]:
                st.page_link("pages/2_Buy.py", label="Buy")
            with cols[4]:
                st.page_link("pages/3_My_Orders.py", label="My Orders")
            with cols[5]:
                st.page_link("pages/4_Dashboard.py", label="Dashboard")
            with cols[6]:
                st.html(f'<div class="mwr-role-label">{right_status or "Signed in as User"}</div>')
            with cols[7]:
                if st.button("Log out", key="nav_logout_user"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")


def status_pill(status: str) -> str:
    cls = {
        "Pending review": "pill-lavender",
        "Pickup photos sent": "pill-lavender",
        "Approved": "pill-green",
        "Admin approved": "pill-green",
        "Delivered": "pill-green",
        "Purchased": "pill-lightblue",
        "Rejected": "pill-red",
        "Held": "pill-red",
    }.get(status, "pill-lightblue")
    return f'<span class="v2-pill {cls}">{status}</span>'


def render_disclaimer() -> None:
    st.html(
        """
        <div class="disclaimer-box">
            <strong>Disclaimer:</strong> Medicine Waste Reduction does not provide medical advice or guarantee
            that any medicine is suitable for any person. Only unopened, factory-sealed, in-date medicines in
            original packaging are accepted, and every pack is reviewed by an admin before listing and again
            at pickup before delivery.
        </div>
        """
    )
