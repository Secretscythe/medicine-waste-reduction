"""Home / How It Works — MedLoop Blister-Pack Scroll-Driven Page (v2)."""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils.db import init_db
from utils.style import apply_v2_theme, render_disclaimer

st.set_page_config(
    page_title="Medicine Waste Reduction — How It Works",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_db()
apply_v2_theme()

# Make the How It Works page 100% full-screen edge-to-edge (navbar appears at the bottom after scrolling)
st.markdown(
    '<style>'
    '.block-container, [data-testid="stMainBlockContainer"] {'
    ' max-width: 100% !important; width: 100% !important; padding: 0 !important; margin: 0 !important; }'
    'iframe[title="streamlit_components_v1.html"], [data-testid="stCustomComponentV1"] iframe {'
    ' width: 100vw !important; max-width: 100% !important; height: 100vh !important; display: block !important; border: none !important; }'
    '.disclaimer-bar { max-width: 1100px; margin: 32px auto 48px !important; padding: 20px 32px 0 !important; }'
    '</style>',
    unsafe_allow_html=True,
)

story_path = Path(__file__).resolve().parent / "components" / "scroll_story.html"
story_html = story_path.read_text(encoding="utf-8")
components.html(story_html, height=840, scrolling=False)

render_disclaimer()
