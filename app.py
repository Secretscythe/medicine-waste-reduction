"""Home / How It Works — MedLoop Blister-Pack Scroll-Driven Page (v2)."""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils.db import init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(
    page_title="Medicine Waste Reduction — How It Works",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_db()
apply_v2_theme()

# Make the How It Works page 100% full-screen edge-to-edge with navbar at top AND revealed at bottom
st.markdown(
    '<style>'
    '.block-container, [data-testid="stMainBlockContainer"] {'
    ' max-width: 100% !important; width: 100% !important; padding: 0 !important; margin: 0 !important; }'
    'div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {'
    ' width: 100% !important; max-width: 100% !important; margin-left: 0 !important; margin-right: 0 !important; }'
    'iframe[title="streamlit_components_v1.html"], [data-testid="stCustomComponentV1"] iframe {'
    ' width: 100vw !important; max-width: 100% !important; height: calc(100vh - 70px) !important; display: block !important; border: none !important; }'
    '.disclaimer-bar { max-width: 1100px; margin: 32px auto 48px !important; padding: 20px 32px 0 !important; }'
    'div[data-testid="stVerticalBlock"]:has(.mwr-hidden-nav-hook) { height: 0 !important; overflow: hidden !important; margin: 0 !important; padding: 0 !important; opacity: 0 !important; pointer-events: none !important; }'
    '</style>',
    unsafe_allow_html=True,
)

render_topbar()

# Hidden native Streamlit link with ?signup=1 so the iframe "Log in to donate" button triggers native SPA routing
with st.container():
    st.markdown('<span class="mwr-hidden-nav-hook"></span>', unsafe_allow_html=True)
    st.page_link("pages/0_Login.py", label="__signup_donate__", query_params={"signup": "1"})

story_path = Path(__file__).resolve().parent / "components" / "scroll_story.html"
story_html = story_path.read_text(encoding="utf-8")
components.html(story_html, height=780, scrolling=False)

render_disclaimer()
