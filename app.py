"""Home / How It Works — Scroll-Driven Animated Landing Page."""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils.db import get_summary_metrics, init_db
from utils.ui import apply_custom_theme, render_disclaimer

st.set_page_config(
    page_title="MedShare — Medicine Waste Reduction & Donation",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_db()
apply_custom_theme()

# Hero header
st.markdown(
    """
    <div style="
        background: linear-gradient(135deg, #BFE3F5 0%, #DFF1FA 60%, #EDE8FB 100%);
        border-radius: 20px;
        padding: 1.75rem 2rem;
        margin-bottom: 1.25rem;
        border: 1px solid #C5E4F5;
    ">
        <span class="pill pill-lavender">Medicine Waste Reduction &amp; Donation Platform</span>
        <h1 style="margin: 0.35rem 0 0.5rem 0; font-size: 2.15rem;">
            Give Unused, Sealed Medicines a Second Purpose
        </h1>
        <p style="margin: 0; font-size: 1.05rem; color: #1A3628; max-width: 780px;">
            Connect unused, unopened medicines with verified charitable clinics and NGOs before they expire.
            Scroll through the interactive story below to see how every donation works step by step.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Scroll-driven interactive story component
story_path = Path(__file__).resolve().parent / "components" / "scroll_story.html"
story_html = story_path.read_text(encoding="utf-8")
components.html(story_html, height=705, scrolling=False)

st.markdown("### Live Platform Impact")
metrics = get_summary_metrics()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Available Listings", metrics["available_listings"], f"{metrics['available_units']} units ready")
c2.metric("Donations Completed", metrics["completed_donations"], f"{metrics['completed_units']} units delivered")
c3.metric("Verified NGOs", metrics["verified_ngos"], "Admin-vetted partners")
c4.metric("Expiring Soon (<3m)", metrics["expiring_soon"], "Priority for pickup")

st.markdown("### Quick Actions")
q1, q2, q3, q4 = st.columns(4)
with q1:
    st.markdown(
        """
        <div class="med-card med-card-accent">
            <h4 style="color:#14532D; margin-top:0;">1. Donate Medicine</h4>
            <p style="font-size:0.9rem; color:#2B4538;">Register sealed, in-date medicines with automatic expiry checks.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/1_Donate.py", label="Go to Donate →", icon="📦")

with q2:
    st.markdown(
        """
        <div class="med-card med-card-accent">
            <h4 style="color:#14532D; margin-top:0;">2. NGO Directory</h4>
            <p style="font-size:0.9rem; color:#2B4538;">Find verified nearby charities, accepted categories, and hours.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/2_NGO_Directory.py", label="Browse Verified NGOs →", icon="🏥")

with q3:
    st.markdown(
        """
        <div class="med-card med-card-accent">
            <h4 style="color:#14532D; margin-top:0;">3. Donation Requests</h4>
            <p style="font-size:0.9rem; color:#2B4538;">NGOs request medicines; donors accept, decline, or complete hand-over.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/3_Requests.py", label="Manage Requests →", icon="🤝")

with q4:
    st.markdown(
        """
        <div class="med-card med-card-accent">
            <h4 style="color:#14532D; margin-top:0;">4. Live Dashboard</h4>
            <p style="font-size:0.9rem; color:#2B4538;">Explore availability by category, city, and expiry status band.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("pages/4_Dashboard.py", label="Open Dashboard →", icon="📊")

render_disclaimer()
