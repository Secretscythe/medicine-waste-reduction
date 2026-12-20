"""Shared clinical healthcare design system (CSS variables, navbar, upload helper, disclaimer)."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, logout_user

# Crisp inline SVG line icons (no emojis)
ICON_CAMERA_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/>'
    '<circle cx="12" cy="13" r="4"/></svg>'
)

ICON_INFO_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink:0;">'
    '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
)

ICON_CHECK_SVG = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)

ICON_SHIELD_SVG = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
)


def apply_v2_theme() -> None:
    """Inject Inter font and clinical CSS-variable design system via st.markdown."""
    st.markdown(
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">',
        unsafe_allow_html=True,
    )
    # Single compact CSS block with zero blank lines so Markdown never splits it
    css = """<style>
:root {
  --color-primary: #14532D;
  --color-primary-hover: #0F3F22;
  --color-primary-soft: #E9F4EE;
  --color-bg: #EEF6FB;
  --color-bg-muted: #E3EFF7;
  --color-surface: #FFFFFF;
  --color-border: #CBD8E2;
  --color-border-strong: #9EB5C4;
  --color-lavender: #B7A6E8;
  --color-lavender-soft: #F1EDFC;
  --color-lavender-text: #4B368A;
  --color-text: #1B262C;
  --color-text-muted: #526470;
  --color-success: #15803D;
  --color-success-bg: #E8F7EE;
  --color-danger: #B91C1C;
  --color-danger-bg: #FEE2E2;
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --shadow-card: 0 1px 3px rgba(15, 31, 23, 0.05), 0 8px 24px rgba(15, 31, 23, 0.04);
  --space-sm: 0.75rem;
  --space-md: 1.25rem;
  --space-lg: 2rem;
}
html, body, [class*="css"], p, li, input, textarea, select, button, label {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background-color: var(--color-bg) !important;
  color: var(--color-text) !important;
  font-size: 16px;
  overflow-x: hidden !important;
}
p, li { font-size: 0.96rem; line-height: 1.6; color: var(--color-text); }
/* Hide Streamlit chrome, default sidebar, menu, and footer */
#MainMenu, footer, [data-testid="stFooter"], [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stSidebar"], [data-testid="stSidebarNav"], [data-testid="collapsedControl"],
button[kind="header"], [data-testid="stHeader"] {
  display: none !important;
  visibility: hidden !important;
}
.block-container {
  padding-top: 0 !important;
  padding-bottom: 3rem !important;
  padding-left: 0 !important;
  padding-right: 0 !important;
  max-width: 100% !important;
  overflow-x: hidden !important;
}
.block-container > div > div > div:not(:first-child) {
  max-width: 1120px;
  width: 100%;
  margin-left: auto;
  margin-right: auto;
  padding-left: 1.5rem;
  padding-right: 1.5rem;
  box-sizing: border-box;
}
/* Top navigation bar */
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {
  background: var(--color-primary) !important;
  padding: 0.65rem 2rem !important;
  align-items: center !important;
  position: sticky;
  top: 0;
  z-index: 999;
  margin: 0 !important;
  max-width: 100% !important;
  box-shadow: 0 2px 10px rgba(15, 31, 23, 0.10);
}
.mwr-topbar-brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: #FFFFFF !important;
  font-size: 1rem;
  font-weight: 600;
  letter-spacing: -0.015em;
  white-space: nowrap;
}
.mwr-logo-mark {
  width: 28px;
  height: 28px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.28);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.mwr-brand-sub {
  font-size: 0.7rem;
  font-weight: 600;
  color: var(--color-lavender-text);
  background: var(--color-lavender-soft);
  padding: 2px 8px;
  border-radius: 999px;
}
.mwr-role-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.24);
  color: #F4FAF7 !important;
  font-size: 0.8rem;
  font-weight: 500;
  padding: 4px 11px;
  border-radius: 999px;
  white-space: nowrap;
}
.mwr-role-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--color-lavender);
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] {
  background: transparent !important;
  border: none !important;
  border-radius: 999px !important;
  padding: 0.36rem 0.72rem !important;
  justify-content: center !important;
  transition: background 0.15s ease !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] p,
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] span {
  color: rgba(255, 255, 255, 0.9) !important;
  font-size: 0.88rem !important;
  font-weight: 500 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"]:hover {
  background: rgba(255, 255, 255, 0.12) !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] {
  background: rgba(183, 166, 232, 0.24) !important;
  box-shadow: inset 0 0 0 1px rgba(183, 166, 232, 0.55);
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] p {
  color: #FFFFFF !important;
  font-weight: 600 !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] {
  background: #FFFFFF !important;
  padding: 0.36rem 0.95rem !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] p {
  color: var(--color-primary) !important;
  font-weight: 600 !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button {
  min-height: 32px !important;
  height: 32px !important;
  padding: 0 0.85rem !important;
  border-radius: 999px !important;
  background: rgba(255, 255, 255, 0.12) !important;
  color: #FFFFFF !important;
  border: 1px solid rgba(255, 255, 255, 0.28) !important;
  font-size: 0.8rem !important;
  font-weight: 500 !important;
}
/* Typography hierarchy */
h1 {
  color: var(--color-text) !important;
  font-size: 1.85rem !important;
  font-weight: 700 !important;
  letter-spacing: -0.025em !important;
  line-height: 1.25 !important;
}
h2 {
  color: var(--color-text) !important;
  font-size: 1.35rem !important;
  font-weight: 600 !important;
  letter-spacing: -0.015em !important;
}
h3 {
  color: var(--color-text) !important;
  font-size: 1.08rem !important;
  font-weight: 600 !important;
}
/* Equal-height white cards using st.container(border=True) */
div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
  display: flex;
  flex-direction: column;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--color-surface) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: var(--radius-md) !important;
  padding: 1.35rem 1.45rem !important;
  box-shadow: var(--shadow-card) !important;
  flex: 1 1 auto;
}
/* Form labels */
.stTextInput label p, .stNumberInput label p, .stSelectbox label p, .stDateInput label p, .stTextArea label p {
  font-size: 13px !important;
  font-weight: 500 !important;
  color: var(--color-text) !important;
  margin-bottom: 2px !important;
}
/* White inputs with soft gray-blue border, 8px radius, dark green focus ring */
.stTextInput [data-baseweb="input"],
.stTextArea [data-baseweb="textarea"],
.stSelectbox [data-baseweb="select"] > div {
  background-color: var(--color-surface) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: var(--radius-sm) !important;
  min-height: 44px !important;
  transition: border-color 0.15s ease, box-shadow 0.15s ease !important;
}
.stTextInput input, .stTextArea textarea {
  background-color: var(--color-surface) !important;
  color: var(--color-text) !important;
  font-size: 0.94rem !important;
}
.stTextInput [data-baseweb="input"]:focus-within,
.stTextArea [data-baseweb="textarea"]:focus-within,
.stSelectbox [data-baseweb="select"] > div:focus-within,
[data-testid="stNumberInputContainer"]:focus-within {
  border-color: var(--color-primary) !important;
  box-shadow: 0 0 0 3px rgba(20, 83, 45, 0.16) !important;
}
/* Unified Quantity Stepper (- / + inside the same white input) */
[data-testid="stNumberInputContainer"] {
  background-color: var(--color-surface) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: var(--radius-sm) !important;
  min-height: 44px !important;
  overflow: hidden !important;
}
[data-testid="stNumberInputContainer"] [data-baseweb="input"] {
  background-color: var(--color-surface) !important;
  border: none !important;
  box-shadow: none !important;
}
[data-testid="stNumberInputContainer"] input {
  background-color: var(--color-surface) !important;
  color: var(--color-text) !important;
  font-size: 0.94rem !important;
}
[data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"] {
  background-color: var(--color-surface) !important;
  color: var(--color-text) !important;
  border: none !important;
  border-left: 1px solid var(--color-border) !important;
  border-radius: 0 !important;
  width: 38px !important;
}
[data-testid="stNumberInputStepDown"]:hover,
[data-testid="stNumberInputStepUp"]:hover {
  background-color: var(--color-primary-soft) !important;
  color: var(--color-primary) !important;
}
/* Primary & Secondary Buttons */
.stButton > button[kind="primary"], .stFormSubmitButton > button {
  min-height: 46px !important;
  background-color: var(--color-primary) !important;
  color: #FFFFFF !important;
  border: 1px solid var(--color-primary) !important;
  border-radius: var(--radius-sm) !important;
  font-weight: 600 !important;
  font-size: 0.94rem !important;
  padding: 0 1.25rem !important;
  transition: background-color 0.16s ease, box-shadow 0.16s ease !important;
}
.stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {
  background-color: var(--color-primary-hover) !important;
  box-shadow: 0 3px 10px rgba(20, 83, 45, 0.22) !important;
}
.stButton > button[kind="secondary"] {
  min-height: 42px !important;
  background-color: var(--color-surface) !important;
  color: var(--color-primary) !important;
  border: 1.5px solid var(--color-border-strong) !important;
  border-radius: var(--radius-sm) !important;
  font-weight: 600 !important;
  font-size: 0.88rem !important;
  padding: 0 1rem !important;
}
.stButton > button[kind="secondary"]:hover {
  border-color: var(--color-primary) !important;
  background-color: var(--color-primary-soft) !important;
}
/* Clean single dashed-border Photo Upload Drop Zones (no separate blue strip!) */
[data-testid="stFileUploader"] {
  padding: 0 !important;
}
[data-testid="stFileUploaderDropzone"] {
  background-color: #FAFCFE !important;
  border: 1.5px dashed var(--color-border-strong) !important;
  border-radius: var(--radius-md) !important;
  padding: 1.15rem 1rem !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.55rem !important;
  text-align: center !important;
  transition: border-color 0.16s ease, background-color 0.16s ease !important;
}
[data-testid="stFileUploaderDropzone"]:hover {
  border-color: var(--color-primary) !important;
  background-color: #F4FAF6 !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  margin-right: 0 !important;
  color: var(--color-text-muted) !important;
  font-size: 0.82rem !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div > span {
  font-size: 0.82rem !important;
  color: var(--color-text-muted) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] small {
  font-size: 0.74rem !important;
  color: #6B7E8C !important;
}
[data-testid="stFileUploaderDropzone"] button {
  background-color: var(--color-surface) !important;
  color: var(--color-primary) !important;
  border: 1px solid var(--color-primary) !important;
  border-radius: 6px !important;
  font-size: 0.82rem !important;
  font-weight: 600 !important;
  padding: 0.35rem 0.9rem !important;
  min-height: 34px !important;
}
[data-testid="stFileUploaderDropzone"] button:hover {
  background-color: var(--color-primary-soft) !important;
}
.upload-slot-header {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  margin-bottom: 0.45rem;
}
.upload-slot-icon {
  color: var(--color-primary);
  margin-top: 1px;
  flex-shrink: 0;
}
.upload-slot-title {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--color-text);
  line-height: 1.3;
}
.upload-slot-req {
  color: var(--color-primary);
  font-weight: 700;
  margin-left: 2px;
}
.upload-slot-helper {
  font-size: 0.78rem;
  color: var(--color-text-muted);
  line-height: 1.35;
  margin-top: 2px;
}
.upload-preview-badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--color-success);
  background: var(--color-success-bg);
  padding: 3px 10px;
  border-radius: 999px;
  margin-bottom: 0.4rem;
}
/* 3-Step Compact Progress Indicator */
.step-flow {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  background: #F7FBFD;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  padding: 0.7rem 0.95rem;
  margin: 0.9rem 0 1rem;
}
.step-flow-item {
  display: flex;
  align-items: center;
  gap: 7px;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--color-text-muted);
}
.step-flow-item.active { color: var(--color-text); font-weight: 600; }
.step-num {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.72rem;
  font-weight: 700;
  background: #E4EEF4;
  color: var(--color-text-muted);
  flex-shrink: 0;
}
.step-flow-item.active .step-num { background: var(--color-primary); color: #FFFFFF; }
.step-flow-item.accent .step-num { background: var(--color-lavender-soft); color: var(--color-lavender-text); border: 1px solid var(--color-lavender); }
.step-sep { flex: 1; height: 1px; background: var(--color-border); min-width: 14px; }
/* Cards & Pills */
.v2-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: 1.1rem 1.25rem;
  margin-bottom: 0.85rem;
  box-shadow: var(--shadow-card);
}
.v2-card-active {
  background: var(--color-surface);
  border: 1.5px solid var(--color-primary);
  border-left: 4px solid var(--color-lavender);
  border-radius: var(--radius-md);
  padding: 1.1rem 1.25rem;
  margin-bottom: 0.85rem;
  box-shadow: 0 2px 10px rgba(20, 83, 45, 0.08);
}
.v2-pill {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 0.24rem 0.72rem;
  border-radius: 999px;
  font-size: 0.76rem;
  font-weight: 600;
  margin-right: 0.35rem;
  white-space: nowrap;
}
.pill-lavender { background: var(--color-lavender-soft); color: var(--color-lavender-text); border: 1px solid rgba(183, 166, 232, 0.65); }
.pill-lightblue { background: var(--color-bg-muted); color: #1E465C; border: 1px solid #C2DAE8; }
.pill-green { background: var(--color-success-bg); color: var(--color-success); border: 1px solid #BBF7D0; }
.pill-red { background: var(--color-danger-bg); color: var(--color-danger); border: 1px solid #FECACA; }
.trust-microcopy {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.78rem;
  color: var(--color-text-muted);
  margin-top: 0.55rem;
}
.photo-placeholder-box {
  background: #FAFCFE;
  border: 1.5px dashed var(--color-border-strong);
  border-radius: var(--radius-md);
  min-height: 165px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: var(--color-text-muted);
  font-size: 0.86rem;
}
/* Slim neutral clinical disclaimer bar */
.disclaimer-bar {
  margin-top: 2rem;
  padding: 0.7rem 1rem;
  border-radius: var(--radius-sm);
  background: var(--color-bg-muted);
  border: 1px solid var(--color-border);
  color: var(--color-text);
  font-size: 0.82rem;
  line-height: 1.45;
  display: flex;
  align-items: flex-start;
  gap: 9px;
}
.disclaimer-bar .info-ico { color: var(--color-primary); margin-top: 2px; }
@media (max-width: 780px) {
  .block-container > div > div > div:not(:first-child) { padding-left: 1rem; padding-right: 1rem; }
  .step-flow { flex-direction: column; align-items: flex-start; }
  .step-sep { display: none; }
}
</style>"""
    st.markdown(css, unsafe_allow_html=True)


def _brand_html() -> str:
    return (
        '<div class="mwr-topbar-brand">'
        '<span class="mwr-logo-mark">'
        '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="9.5" y="3" width="5" height="18" rx="2.5" fill="#FFFFFF"/>'
        '<rect x="3" y="9.5" width="18" height="5" rx="2.5" fill="#B7A6E8"/>'
        '</svg>'
        '</span>'
        '<span>Medicine Waste Reduction</span>'
        '<span class="mwr-brand-sub">MedLoop</span>'
        '</div>'
    )


def render_topbar(right_status: str | None = None) -> None:
    """Render the clinical dark-green top navigation bar."""
    user = get_current_user()

    if user is None:
        cols = st.columns([3.8, 0.92, 0.68, 0.56, 0.85, 0.72], gap="small")
        with cols[0]:
            st.markdown(_brand_html(), unsafe_allow_html=True)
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
            cols = st.columns([3.2, 0.9, 1.0, 0.85, 1.3, 0.68], gap="small")
            with cols[0]:
                st.markdown(_brand_html(), unsafe_allow_html=True)
            with cols[1]:
                st.page_link("app.py", label="How it works")
            with cols[2]:
                st.page_link("pages/5_Admin.py", label="Review queue")
            with cols[3]:
                st.page_link("pages/4_Dashboard.py", label="Dashboard")
            with cols[4]:
                st.markdown(
                    f'<div style="display:flex; justify-content:flex-end;">'
                    f'<span class="mwr-role-pill"><span class="mwr-role-dot"></span>{right_status or "Admin: review queue"}</span></div>',
                    unsafe_allow_html=True,
                )
            with cols[5]:
                if st.button("Log out", key="nav_logout_admin"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")
        elif role == "driver":
            cols = st.columns([2.6, 0.88, 0.66, 0.55, 0.88, 0.92, 1.15, 0.68], gap="small")
            with cols[0]:
                st.markdown(_brand_html(), unsafe_allow_html=True)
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
                st.markdown(
                    f'<div style="display:flex; justify-content:flex-end;">'
                    f'<span class="mwr-role-pill"><span class="mwr-role-dot"></span>{right_status or "Signed in as Driver"}</span></div>',
                    unsafe_allow_html=True,
                )
            with cols[7]:
                if st.button("Log out", key="nav_logout_driver"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")
        else:
            cols = st.columns([2.8, 0.9, 0.68, 0.56, 0.88, 0.84, 1.15, 0.68], gap="small")
            with cols[0]:
                st.markdown(_brand_html(), unsafe_allow_html=True)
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
                st.markdown(
                    f'<div style="display:flex; justify-content:flex-end;">'
                    f'<span class="mwr-role-pill"><span class="mwr-role-dot"></span>{right_status or "Signed in as User"}</span></div>',
                    unsafe_allow_html=True,
                )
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
    """Render a slim, neutral clinical info bar with an inline SVG info icon."""
    st.markdown(
        f'<div class="disclaimer-bar">'
        f'<span class="info-ico">{ICON_INFO_SVG}</span>'
        f'<span><strong>Disclaimer:</strong> Medicine Waste Reduction does not provide medical advice or guarantee '
        f'suitability for any person. Only unopened, factory-sealed, in-date medicines in original packaging are accepted; '
        f'every pack is reviewed by an admin before listing and again at pickup.</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
