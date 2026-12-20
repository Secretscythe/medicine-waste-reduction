"""Home / How It Works — MedLoop Blister-Pack Scroll-Driven Page (v2)."""

from __future__ import annotations

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from utils.db import init_db
from utils.donate_section import render_v2_donate_form
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(
    page_title="Medicine Waste Reduction — How It Works",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_db()
apply_v2_theme()

# Make the Light Blue scroll-story iframe full-bleed right below the dark green top bar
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
    .block-container > div > div > div:has(iframe) {
        max-width: 100% !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
    </style>
    """
)

render_topbar()

story_path = Path(__file__).resolve().parent / "components" / "scroll_story.html"
story_html = story_path.read_text(encoding="utf-8")
components.html(story_html, height=760, scrolling=False)

render_disclaimer()
render_v2_donate_form(key_prefix="home_don")
