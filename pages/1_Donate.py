"""Page 1: Donate a Medicine — Registration Form with Expiry Validation."""

from __future__ import annotations

import streamlit as st

from utils.db import init_db
from utils.donate_ui import render_donate_section
from utils.ui import apply_custom_theme, render_disclaimer, render_top_navbar

st.set_page_config(page_title="Donate a Medicine | MedShare", page_icon="📦", layout="wide")
init_db()
apply_custom_theme()
render_top_navbar(active="Donate", dark=True)

render_donate_section(key_prefix="page_donate")
render_disclaimer()
