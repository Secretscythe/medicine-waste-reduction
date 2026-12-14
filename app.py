"""Home / How It Works — Full-Screen Pitch-Black Neon 360° Scroll Page + Live Impact + Donate."""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils.db import get_summary_metrics, init_db
from utils.donate_ui import render_donate_section
from utils.ui import apply_custom_theme, render_disclaimer, render_top_navbar

st.set_page_config(
    page_title="MedShare — 360° Medicine Waste Reduction",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_db()
apply_custom_theme()

# Override iframe & Home full-bleed layout on top of the shared dark neon theme
st.html(
    """
    <style>
    iframe[title="streamlit_components_v1.html"],
    [data-testid="stCustomComponentV1"] iframe {
        width: 100% !important;
        height: calc(100vh - 58px) !important;
        display: block !important;
        border: none !important;
    }
    /* Make the 360° scroll component full-width while keeping lower content centered */
    .block-container > div > div > div:has(iframe) {
        max-width: 100% !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
    </style>
    """
)

# Coca-Cola-style horizontal top navigation bar
render_top_navbar(active="Home", dark=True)

# Full-screen 360° scroll-driven interactive story component
story_path = Path(__file__).resolve().parent / "components" / "scroll_story.html"
story_html = story_path.read_text(encoding="utf-8")
components.html(story_html, height=820, scrolling=False)

# Live Platform Impact
st.markdown("<h3 style='color:#F7FBFD; margin-top:2rem; margin-bottom:1rem;'>Live Platform Impact</h3>", unsafe_allow_html=True)
metrics = get_summary_metrics()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Available Listings", metrics["available_listings"], f"{metrics['available_units']} units ready")
c2.metric("Donations Completed", metrics["completed_donations"], f"{metrics['completed_units']} units delivered")
c3.metric("Verified NGOs", metrics["verified_ngos"], "Admin-vetted partners")
c4.metric("Expiring Soon (<3m)", metrics["expiring_soon"], "Priority pickup")

# Donate a Medicine section directly below Live Platform Impact
render_donate_section(key_prefix="home_donate")

render_disclaimer()
