"""Shared UI styling, components, and disclaimer for the platform."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "light_blue": "#BFE3F5",
    "dark_green": "#14532D",
    "lavender": "#B7A6E8",
    "text": "#0F1F17",
    "surface": "#F7FBFD",
}


def apply_custom_theme() -> None:
    """Inject consistent calm health-service styling across every page."""
    st.markdown(
        """
        <style>
        /* Typography & layout polish */
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 3rem;
            max-width: 1180px;
        }
        h1, h2, h3 {
            color: #14532D !important;
            letter-spacing: -0.02em;
        }
        /* Metric cards */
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
        /* Primary buttons */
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
        /* Subtle cards */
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
