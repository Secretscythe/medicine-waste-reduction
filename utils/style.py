"""Shared warm, accessible clinical styling (Inter font, CSS variables, navbar, disclaimer)."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, logout_user

ICON_CAMERA_SVG = (
    '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/>'
    '<circle cx="12" cy="13" r="4"/></svg>'
)

ICON_INFO_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink:0;">'
    '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
)

ICON_CHECK_SVG = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)

ICON_SHIELD_SVG = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
)


def apply_v2_theme() -> None:
    """Inject Inter font and warm, high-contrast shared CSS via st.markdown."""
    st.markdown(
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">',
        unsafe_allow_html=True,
    )
    css = """<style>
:root {
  --color-primary: #14532D;
  --color-primary-hover: #0E3D20;
  --color-primary-soft: #E9F4EE;
  --color-bg-top: #F7FBFD;
  --color-bg-bottom: #EAF5FB;
  --color-light-blue: #BFE3F5;
  --color-disclaimer-bg: #E4F1F8;
  --color-surface: #FFFFFF;
  --color-card-border: #D5E4EC;
  --color-input-border: #9DB5A6;
  --color-lavender: #B7A6E8;
  --color-lavender-soft: #F4F1FD;
  --color-lavender-pill: #E8E1FA;
  --color-text: #0F1F17;
  --color-text-muted: #5B6F63;
  --color-success: #14532D;
  --color-success-bg: #E4F5EB;
  --color-danger: #991B1B;
  --color-danger-bg: #FEE2E2;
  --shadow-card: 0 6px 20px rgba(20, 83, 45, 0.08);
}
html, body, [class*="css"], p, li, input, textarea, select, button, label {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: linear-gradient(180deg, var(--color-bg-top) 0%, var(--color-bg-bottom) 100%) !important;
  background-attachment: fixed !important;
  color: var(--color-text) !important;
  font-size: 16px !important;
  line-height: 1.55 !important;
  overflow-x: hidden !important;
}
p, li {
  font-size: 16px;
  line-height: 1.55;
  color: var(--color-text);
}
/* Hide Streamlit's default header, menu, and footer */
#MainMenu, footer, [data-testid="stFooter"], [data-testid="stToolbar"],
[data-testid="stDecoration"], header[data-testid="stHeader"] {
  display: none !important;
  visibility: hidden !important;
}
.block-container {
  padding-top: 0 !important;
  padding-bottom: 3.5rem !important;
  padding-left: 0 !important;
  padding-right: 0 !important;
  max-width: 100% !important;
  overflow-x: hidden !important;
}
/* Centered 1100px container with 32px desktop / 16px mobile side padding */
.block-container > div > div > div:not(:first-child) {
  max-width: 1100px !important;
  width: 100% !important;
  margin-left: auto !important;
  margin-right: auto !important;
  padding-left: 32px !important;
  padding-right: 32px !important;
  box-sizing: border-box !important;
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
  font-size: 0.72rem;
  font-weight: 600;
  color: #0F1F17;
  background: var(--color-lavender);
  padding: 2px 9px;
  border-radius: 999px;
}
.mwr-role-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.28);
  color: #FFFFFF !important;
  font-size: 0.82rem;
  font-weight: 500;
  padding: 4px 12px;
  border-radius: 999px;
  white-space: nowrap;
}
.mwr-role-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--color-lavender);
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] {
  background: transparent !important;
  border: none !important;
  border-radius: 999px !important;
  padding: 0.36rem 0.72rem !important;
  justify-content: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] p,
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] span {
  color: #FFFFFF !important;
  font-size: 0.88rem !important;
  font-weight: 500 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"]:hover {
  background: rgba(255, 255, 255, 0.14) !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] {
  background: rgba(183, 166, 232, 0.28) !important;
  box-shadow: inset 0 0 0 1px rgba(183, 166, 232, 0.65);
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] {
  background: #FFFFFF !important;
  padding: 0.36rem 0.95rem !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] p {
  color: var(--color-primary) !important;
  font-weight: 600 !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button,
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button p {
  min-height: 32px !important;
  height: 32px !important;
  padding: 0 0.85rem !important;
  border-radius: 999px !important;
  background: rgba(255, 255, 255, 0.14) !important;
  color: #FFFFFF !important;
  border: 1px solid rgba(255, 255, 255, 0.3) !important;
  font-size: 0.82rem !important;
  font-weight: 600 !important;
}
/* Typography */
h1 {
  color: var(--color-text) !important;
  font-size: 40px !important;
  font-weight: 700 !important;
  letter-spacing: -0.025em !important;
  line-height: 1.18 !important;
}
h2 {
  color: var(--color-text) !important;
  font-size: 1.45rem !important;
  font-weight: 700 !important;
}
h3 {
  color: var(--color-text) !important;
  font-size: 1.15rem !important;
  font-weight: 700 !important;
}
.donate-subtitle {
  margin: 0.45rem 0 0;
  color: var(--color-text);
  font-size: 16px;
  line-height: 1.55;
  max-width: 680px;
}
/* 24px gap between two-column cards + equal height */
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stVerticalBlockBorderWrapper"]) {
  gap: 24px !important;
  align-items: stretch !important;
}
div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
  display: flex;
  flex-direction: column;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--color-surface) !important;
  border: 1px solid var(--color-card-border) !important;
  border-radius: 16px !important;
  padding: 28px !important;
  box-shadow: var(--shadow-card) !important;
  flex: 1 1 auto;
}
/* Labels: 15px semibold, 8px above each input */
.stTextInput label, .stNumberInput label, .stSelectbox label, .stDateInput label, .stTextArea label {
  margin-bottom: 8px !important;
}
.stTextInput label p, .stNumberInput label p, .stSelectbox label p, .stDateInput label p, .stTextArea label p {
  font-size: 15px !important;
  font-weight: 600 !important;
  color: var(--color-text) !important;
  line-height: 1.35 !important;
}
/* Inputs: 48px tall, 10px radius, 1px #9DB5A6 border, 2px #14532D focus ring */
.stTextInput [data-baseweb="input"],
.stTextArea [data-baseweb="textarea"],
.stSelectbox [data-baseweb="select"] > div {
  background-color: var(--color-surface) !important;
  border: 1px solid var(--color-input-border) !important;
  border-radius: 10px !important;
  min-height: 48px !important;
  transition: border-color 0.15s ease, box-shadow 0.15s ease !important;
}
.stTextInput input, .stTextArea textarea {
  background-color: var(--color-surface) !important;
  color: var(--color-text) !important;
  font-size: 16px !important;
  min-height: 46px !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
  color: var(--color-text-muted) !important;
  opacity: 1 !important;
}
.stTextInput [data-baseweb="input"]:focus-within,
.stTextArea [data-baseweb="textarea"]:focus-within,
.stSelectbox [data-baseweb="select"] > div:focus-within,
[data-testid="stNumberInputContainer"]:focus-within {
  border-color: var(--color-primary) !important;
  box-shadow: 0 0 0 2px var(--color-primary) !important;
}
/* Unified Quantity stepper inside 48px white input */
[data-testid="stNumberInputContainer"] {
  background-color: var(--color-surface) !important;
  border: 1px solid var(--color-input-border) !important;
  border-radius: 10px !important;
  min-height: 48px !important;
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
  font-size: 16px !important;
  min-height: 46px !important;
}
[data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"] {
  background-color: var(--color-surface) !important;
  color: var(--color-text) !important;
  border: none !important;
  border-left: 1px solid var(--color-input-border) !important;
  border-radius: 0 !important;
  width: 42px !important;
}
[data-testid="stNumberInputStepDown"]:hover,
[data-testid="stNumberInputStepUp"]:hover {
  background-color: var(--color-primary-soft) !important;
  color: var(--color-primary) !important;
}
/* Primary Button ("Send for review"): #FFFFFF text on #14532D, 52px tall, 10px radius, bold 16px */
.stButton > button[kind="primary"],
.stFormSubmitButton > button {
  min-height: 52px !important;
  height: 52px !important;
  width: 100% !important;
  background-color: var(--color-primary) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 10px !important;
  font-weight: 700 !important;
  font-size: 16px !important;
  padding: 0 1.4rem !important;
  transition: background-color 0.16s ease, box-shadow 0.16s ease !important;
}
.stButton > button[kind="primary"] p,
.stButton > button[kind="primary"] span,
.stButton > button[kind="primary"] div,
.stFormSubmitButton > button p,
.stFormSubmitButton > button span {
  color: #FFFFFF !important;
  font-weight: 700 !important;
  font-size: 16px !important;
}
.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button:hover {
  background-color: var(--color-primary-hover) !important;
  box-shadow: 0 6px 16px rgba(20, 83, 45, 0.24) !important;
}
.stButton > button[kind="secondary"] {
  min-height: 44px !important;
  background-color: var(--color-surface) !important;
  color: var(--color-primary) !important;
  border: 1.5px solid var(--color-primary) !important;
  border-radius: 10px !important;
  font-weight: 600 !important;
  font-size: 15px !important;
  padding: 0 1rem !important;
}
.stButton > button[kind="secondary"] p {
  color: var(--color-primary) !important;
  font-weight: 600 !important;
}
.stButton > button[kind="secondary"]:hover {
  background-color: var(--color-primary-soft) !important;
}
/* Warm Photo Upload Drop Zones: 2px dashed #14532D, #F4F1FD lavender tint, 16px radius, 36px padding, #BFE3F5 hover */
[data-testid="stFileUploader"] {
  padding: 0 !important;
}
[data-testid="stFileUploaderDropzone"] {
  background-color: var(--color-lavender-soft) !important;
  border: 2px dashed var(--color-primary) !important;
  border-radius: 16px !important;
  padding: 36px 24px !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 10px !important;
  text-align: center !important;
  transition: background-color 0.18s ease, border-color 0.18s ease !important;
}
[data-testid="stFileUploaderDropzone"]:hover {
  background-color: var(--color-light-blue) !important;
  border-color: var(--color-primary) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  margin-right: 0 !important;
  color: var(--color-text) !important;
  font-size: 14px !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div > span {
  font-size: 14px !important;
  font-weight: 500 !important;
  color: var(--color-text) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] small {
  font-size: 14px !important;
  color: var(--color-text-muted) !important;
}
[data-testid="stFileUploaderDropzone"] button {
  background-color: var(--color-surface) !important;
  color: var(--color-primary) !important;
  border: 1.5px solid var(--color-primary) !important;
  border-radius: 8px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  padding: 0.45rem 1.1rem !important;
  min-height: 38px !important;
}
[data-testid="stFileUploaderDropzone"] button:hover {
  background-color: var(--color-primary) !important;
  color: #FFFFFF !important;
}
.upload-slot-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}
.upload-slot-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: var(--color-lavender-soft);
  border: 1px solid #DCD3F5;
  color: var(--color-primary);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.upload-slot-title {
  font-size: 15px;
  font-weight: 600;
  color: var(--color-text);
  line-height: 1.35;
}
.upload-slot-req {
  color: var(--color-primary);
  font-weight: 700;
  margin-left: 3px;
}
.upload-slot-helper {
  font-size: 14px;
  color: var(--color-text-muted);
  line-height: 1.4;
  margin-top: 2px;
}
.upload-preview-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  font-weight: 600;
  color: var(--color-success);
  background: var(--color-success-bg);
  padding: 4px 12px;
  border-radius: 999px;
  margin-bottom: 8px;
}
/* 3-Step Progress Bar: generous spacing, 14px labels, lavender highlight behind Step 1 */
.step-flow {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  background: #F7FBFD;
  border: 1px solid var(--color-card-border);
  border-radius: 12px;
  padding: 14px 16px;
  margin: 20px 0 18px;
}
.step-flow-item {
  display: flex;
  align-items: center;
  gap: 9px;
  font-size: 14px;
  font-weight: 500;
  color: var(--color-text);
  padding: 6px 10px;
  border-radius: 10px;
}
.step-flow-item.step-one-highlight {
  background: var(--color-lavender-pill);
  border: 1px solid var(--color-lavender);
  font-weight: 600;
  color: var(--color-text);
}
.step-num {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  background: #E4F1F8;
  color: var(--color-text);
  flex-shrink: 0;
}
.step-flow-item.step-one-highlight .step-num {
  background: var(--color-primary);
  color: #FFFFFF;
}
.step-sep {
  flex: 1;
  height: 2px;
  background: var(--color-card-border);
  min-width: 16px;
}
/* Cards & Status Pills */
.v2-card {
  background: var(--color-surface);
  border: 1px solid var(--color-card-border);
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 16px;
  box-shadow: var(--shadow-card);
}
.v2-card-active {
  background: var(--color-surface);
  border: 1.5px solid var(--color-primary);
  border-left: 4px solid var(--color-lavender);
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 16px;
  box-shadow: var(--shadow-card);
}
.v2-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 14px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 600;
  margin-right: 6px;
  white-space: nowrap;
  color: var(--color-text);
}
.pill-lavender {
  background: var(--color-lavender-pill);
  color: var(--color-text);
  border: 1.5px solid var(--color-lavender);
}
.pill-lightblue {
  background: var(--color-disclaimer-bg);
  color: var(--color-text);
  border: 1px solid #BDD8E8;
}
.pill-green {
  background: var(--color-success-bg);
  color: var(--color-success);
  border: 1px solid #9AD5B4;
}
.pill-red {
  background: var(--color-danger-bg);
  color: var(--color-danger);
  border: 1px solid #FCA5A5;
}
.trust-microcopy {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: var(--color-text-muted);
  margin-top: 12px;
  line-height: 1.45;
}
.photo-placeholder-box {
  background: var(--color-lavender-soft);
  border: 2px dashed var(--color-primary);
  border-radius: 16px;
  min-height: 170px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: var(--color-text);
  font-size: 14px;
}
/* Calm disclaimer note under the form: 14px, #E4F1F8 background, 12px radius */
.disclaimer-bar {
  margin-top: 24px;
  padding: 14px 18px;
  border-radius: 12px;
  background: var(--color-disclaimer-bg);
  border: 1px solid var(--color-card-border);
  color: var(--color-text);
  font-size: 14px;
  line-height: 1.55;
  display: flex;
  align-items: flex-start;
  gap: 10px;
}
.disclaimer-bar .info-ico {
  color: var(--color-primary);
  margin-top: 3px;
}
@media (max-width: 780px) {
  .block-container > div > div > div:not(:first-child) {
    padding-left: 16px !important;
    padding-right: 16px !important;
  }
  h1 { font-size: 30px !important; }
  div[data-testid="stVerticalBlockBorderWrapper"] { padding: 20px !important; }
  .step-flow { flex-direction: column; align-items: stretch; gap: 10px; }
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
    """Render the dark-green top navigation bar."""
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
    """Render a calm 14px light-blue note underneath the form."""
    st.markdown(
        f'<div class="disclaimer-bar">'
        f'<span class="info-ico">{ICON_INFO_SVG}</span>'
        f'<span><strong>Disclaimer:</strong> Medicine Waste Reduction does not provide medical advice or guarantee '
        f'suitability for any person. Only unopened, factory-sealed, in-date medicines in original packaging are accepted; '
        f'every pack is reviewed by an admin before listing and again at pickup.</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
