"""Page 1: Donate a Medicine — Exact v2 Mockup with Required Front & Back Photos."""

from __future__ import annotations

import streamlit as st

from utils.auth import require_role
from utils.db import init_db
from utils.donate_section import render_v2_donate_form
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(page_title="Donate a Medicine | Medicine Waste Reduction", page_icon="📦", layout="wide")
init_db()
apply_v2_theme()
render_topbar(right_status="Signed in as User")

require_role(("user", "driver"), "Donate a medicine")

render_v2_donate_form(key_prefix="page_don")
render_disclaimer()
