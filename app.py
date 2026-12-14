"""Home / How It Works — Full-Screen Dark Neon 360° Scroll-Driven Landing Page."""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils.db import get_summary_metrics, init_db
from utils.ui import render_disclaimer

st.set_page_config(
    page_title="MedShare — 360° Medicine Waste Reduction",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_db()

# Full-screen obsidian black + neon styling for the Home experience
st.markdown(
    """
    <style>
    /* Full-bleed dark viewport with zero margins around the 360° scroll stage */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-color: #04060A !important;
        color: #F1F7FF !important;
    }
    [data-testid="stHeader"] {
        background: transparent !important;
    }
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    iframe[title="streamlit_components_v1.html"],
    [data-testid="stCustomComponentV1"] iframe {
        width: 100% !important;
        height: 100vh !important;
        display: block !important;
        border: none !important;
    }
    /* Below-the-fold dark neon section */
    .home-lower {
        max-width: 1180px;
        margin: 0 auto;
        padding: 2.2rem 2rem 3rem;
    }
    div[data-testid="stMetric"] {
        background: rgba(11, 16, 26, 0.9) !important;
        border: 1px solid rgba(0, 240, 255, 0.24) !important;
        border-left: 4px solid #00FF9D !important;
        border-radius: 14px !important;
        padding: 1rem 1.15rem !important;
    }
    div[data-testid="stMetricLabel"] { color: #93A7BF !important; }
    div[data-testid="stMetricValue"] { color: #00FF9D !important; }
    div[data-testid="stMetricDelta"] { color: #B86BFF !important; }
    .neon-card {
        background: rgba(11, 16, 26, 0.88);
        border: 1px solid rgba(0, 240, 255, 0.2);
        border-top: 3px solid #B86BFF;
        border-radius: 16px;
        padding: 1.15rem 1.25rem;
        margin-bottom: 0.6rem;
    }
    .neon-card h4 { color: #00F0FF !important; margin: 0 0 0.4rem 0; }
    .neon-card p { color: #9BB2CE; font-size: 0.9rem; margin: 0; }
    .disclaimer-box {
        margin-top: 2rem;
        padding: 1rem 1.25rem;
        border-radius: 12px;
        background: rgba(15, 22, 36, 0.9);
        border: 1px solid rgba(184, 107, 255, 0.35);
        color: #B8CAE0;
        font-size: 0.86rem;
        line-height: 1.55;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Full-screen 360° scroll-driven interactive story component
story_path = Path(__file__).resolve().parent / "components" / "scroll_story.html"
story_html = story_path.read_text(encoding="utf-8")
components.html(story_html, height=820, scrolling=False)

# Below-the-fold live impact & navigation links
st.markdown('<div class="home-lower">', unsafe_allow_html=True)
st.markdown("<h3 style='color:#FFFFFF; margin-bottom:1rem;'>Live Platform Impact</h3>", unsafe_allow_html=True)
metrics = get_summary_metrics()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Available Listings", metrics["available_listings"], f"{metrics['available_units']} units ready")
c2.metric("Donations Completed", metrics["completed_donations"], f"{metrics['completed_units']} units delivered")
c3.metric("Verified NGOs", metrics["verified_ngos"], "Admin-vetted partners")
c4.metric("Expiring Soon (<3m)", metrics["expiring_soon"], "Priority pickup")

st.markdown("<h3 style='color:#FFFFFF; margin:1.6rem 0 0.9rem;'>Start Using the Platform</h3>", unsafe_allow_html=True)
q1, q2, q3, q4 = st.columns(4)
with q1:
    st.markdown(
        '<div class="neon-card"><h4>1. Donate Medicine</h4><p>Register sealed, in-date medicines with automatic expiry checks.</p></div>',
        unsafe_allow_html=True,
    )
    st.page_link("pages/1_Donate.py", label="Go to Donate →", icon="📦")
with q2:
    st.markdown(
        '<div class="neon-card"><h4>2. NGO Directory</h4><p>Find verified nearby charities, accepted categories, and hours.</p></div>',
        unsafe_allow_html=True,
    )
    st.page_link("pages/2_NGO_Directory.py", label="Browse Verified NGOs →", icon="🏥")
with q3:
    st.markdown(
        '<div class="neon-card"><h4>3. Donation Requests</h4><p>NGOs request medicines; donors accept, decline, or complete.</p></div>',
        unsafe_allow_html=True,
    )
    st.page_link("pages/3_Requests.py", label="Manage Requests →", icon="🤝")
with q4:
    st.markdown(
        '<div class="neon-card"><h4>4. Live Dashboard</h4><p>Explore availability by category, city, and expiry band.</p></div>',
        unsafe_allow_html=True,
    )
    st.page_link("pages/4_Dashboard.py", label="Open Dashboard →", icon="📊")

render_disclaimer()
st.markdown("</div>", unsafe_allow_html=True)
