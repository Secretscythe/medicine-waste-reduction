"""Shared NGLORA 'Apothecary's Formulary' design system (stark, flat, parchment & charcoal)."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, logout_user

ICON_CAMERA_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">'
    '<path d="M23 19H1V7h5l2-3h8l2 3h5v12z"/>'
    '<circle cx="12" cy="13" r="4"/></svg>'
)

ICON_CHECK_SVG = (
    '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)

ICON_INFO_SVG = (
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.8" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true" style="flex-shrink:0;">'
    '<circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>'
)


def apply_v2_theme() -> None:
    """Inject Inter + Optima/Palatino/Georgia typography and NGLORA flat parchment CSS."""
    st.markdown(
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap" rel="stylesheet">',
        unsafe_allow_html=True,
    )
    css = """<style>
:root {
  --color-parchment: #fffef2;
  --color-charcoal: #333333;
  --color-black: #000000;
  --color-stone: #666666;
  --color-border: rgba(51, 51, 51, 0.2);
  --color-border-dashed: rgba(51, 51, 51, 0.4);
  --color-carbon: #252525;
  --color-on-dark: #ffffff;
  --color-umber: #945c26;
  --unit: 4px;
}
html, body, [class*="css"], p, li, input, textarea, select, button, label {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', sans-serif !important;
  box-shadow: none !important;
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--color-parchment) !important;
  color: var(--color-charcoal) !important;
  font-size: 14px !important;
  line-height: 1.6 !important;
  overflow-x: hidden !important;
}
p, li {
  font-size: 14px;
  line-height: 1.6;
  color: var(--color-charcoal);
}
/* Hide Streamlit default header, menu, and footer */
#MainMenu, footer, [data-testid="stFooter"], [data-testid="stToolbar"],
[data-testid="stDecoration"], header[data-testid="stHeader"] {
  display: none !important;
  visibility: hidden !important;
}
/* Centered 1100px container with generous 64px desktop side padding (20px on mobile) */
.block-container,
[data-testid="stMainBlockContainer"] {
  padding-top: 0 !important;
  padding-bottom: 64px !important;
  padding-left: 64px !important;
  padding-right: 64px !important;
  max-width: 1100px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  box-sizing: border-box !important;
}
/* Carbon (#252525) flat full-bleed top bar */
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {
  background: var(--color-carbon) !important;
  padding: 18px 64px 24px !important;
  align-items: center !important;
  position: sticky;
  top: 0;
  z-index: 999;
  width: 100vw !important;
  max-width: 100vw !important;
  margin-left: calc(50% - 50vw) !important;
  margin-right: calc(50% - 50vw) !important;
  border-bottom: 1px solid var(--color-charcoal) !important;
  box-shadow: none !important;
}
.mwr-topbar-brand {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  color: var(--color-on-dark) !important;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.2;
  letter-spacing: -0.01em;
  white-space: nowrap;
  padding-bottom: 6px;
}
.mwr-brand-sub {
  font-size: 12px;
  font-weight: 700;
  color: var(--color-on-dark);
  border: 1px solid rgba(255, 255, 255, 0.35);
  padding: 3px 10px;
  border-radius: 0px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}
.mwr-role-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: var(--color-on-dark) !important;
  font-size: 11px;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 0px;
  white-space: nowrap;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] {
  background: transparent !important;
  border: none !important;
  border-radius: 0px !important;
  padding: 4px 10px !important;
  justify-content: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] p,
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"] span {
  color: var(--color-on-dark) !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] p {
  font-weight: 700 !important;
  text-decoration: underline !important;
  text-underline-offset: 6px !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] {
  border: 1px solid var(--color-on-dark) !important;
  padding: 4px 12px !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button,
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button * {
  min-height: 32px !important;
  height: 32px !important;
  padding: 0 12px !important;
  border-radius: 0px !important;
  background: transparent !important;
  color: var(--color-on-dark) !important;
  border: 1px solid rgba(255, 255, 255, 0.4) !important;
  font-size: 12px !important;
  font-weight: 700 !important;
}
/* Typography */
h1, .formulary-headline {
  font-family: Optima, Palatino, 'Palatino Linotype', Georgia, serif !important;
  font-weight: 400 !important;
  font-size: 31px !important;
  line-height: 1.33 !important;
  color: var(--color-charcoal) !important;
  letter-spacing: 0 !important;
}
h2 {
  font-family: 'Inter', sans-serif !important;
  font-size: 30px !important;
  font-weight: 400 !important;
  color: var(--color-charcoal) !important;
}
h3 {
  font-family: 'Inter', sans-serif !important;
  font-size: 18px !important;
  font-weight: 700 !important;
  color: var(--color-charcoal) !important;
}
.formulary-hero {
  text-align: center;
  max-width: 640px;
  margin: 60px auto 60px;
}
.formulary-subtitle {
  margin: 12px auto 16px;
  font-size: 14px;
  line-height: 1.6;
  color: var(--color-stone);
  font-weight: 400;
}
/* Symmetrical two-column cards: 0px radius, 1px border, 24px padding, zero shadows */
div[data-testid="stHorizontalBlock"]:has(.st-key-donate_form_card),
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stVerticalBlockBorderWrapper"]) {
  gap: 24px !important;
  align-items: stretch !important;
}
div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
  display: flex;
  flex-direction: column;
}
.st-key-donate_form_card,
.st-key-donate_photos_card,
div[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--color-parchment) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  padding: 24px !important;
  box-shadow: none !important;
  flex: 1 1 auto;
}
/* Labels: 14px bold Inter above each input */
.stTextInput label, .stNumberInput label, .stSelectbox label, .stDateInput label, .stTextArea label {
  margin-bottom: 8px !important;
}
.stTextInput label p, .stNumberInput label p, .stSelectbox label p, .stDateInput label p, .stTextArea label p {
  font-size: 14px !important;
  font-weight: 700 !important;
  color: var(--color-charcoal) !important;
  line-height: 1.4 !important;
}
/* Inputs: #fffef2 background, #333333 text, 1px rgba(51,51,51,0.2), 0px radius, 12px 20px padding, 14px text */
.stTextInput [data-baseweb="input"],
.stTextArea [data-baseweb="textarea"],
.stSelectbox [data-baseweb="select"] > div {
  background-color: var(--color-parchment) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  min-height: 46px !important;
  box-shadow: none !important;
}
.stTextInput input, .stTextArea textarea {
  background-color: var(--color-parchment) !important;
  color: var(--color-charcoal) !important;
  font-size: 14px !important;
  padding: 12px 20px !important;
  border-radius: 0px !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
  color: var(--color-stone) !important;
  opacity: 1 !important;
}
.stTextInput [data-baseweb="input"]:focus-within,
.stTextArea [data-baseweb="textarea"]:focus-within,
.stSelectbox [data-baseweb="select"] > div:focus-within,
[data-testid="stNumberInputContainer"]:focus-within {
  border: 1px solid var(--color-charcoal) !important;
  box-shadow: none !important;
}
/* Unified flat 0px radius quantity stepper */
[data-testid="stNumberInputContainer"] {
  background-color: var(--color-parchment) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  min-height: 46px !important;
  overflow: hidden !important;
  box-shadow: none !important;
}
[data-testid="stNumberInputContainer"] [data-baseweb="input"] {
  background-color: var(--color-parchment) !important;
  border: none !important;
  box-shadow: none !important;
}
[data-testid="stNumberInputContainer"] input {
  background-color: var(--color-parchment) !important;
  color: var(--color-charcoal) !important;
  font-size: 14px !important;
  padding: 12px 16px !important;
}
[data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"] {
  background-color: var(--color-parchment) !important;
  color: var(--color-charcoal) !important;
  border: none !important;
  border-left: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  width: 40px !important;
}
[data-testid="stNumberInputStepDown"]:hover,
[data-testid="stNumberInputStepUp"]:hover {
  background-color: var(--color-charcoal) !important;
  color: var(--color-parchment) !important;
}
/* Primary Button ("Send for review"): #333333 bg, #fffef2 text, 12px 24px, 0px radius, no border, 14px Inter, #000000 hover */
button[data-testid="stBaseButton-primary"],
button[data-testid="baseButton-primary"],
.stButton > button[kind="primary"],
.stFormSubmitButton > button {
  background-color: var(--color-charcoal) !important;
  color: var(--color-parchment) !important;
  padding: 12px 24px !important;
  min-height: 46px !important;
  width: 100% !important;
  border: none !important;
  border-radius: 0px !important;
  font-size: 14px !important;
  font-weight: 700 !important;
  box-shadow: none !important;
}
button[data-testid="stBaseButton-primary"] *,
button[data-testid="baseButton-primary"] *,
.stButton > button[kind="primary"] *,
.stFormSubmitButton > button * {
  color: var(--color-parchment) !important;
  font-size: 14px !important;
  font-weight: 700 !important;
}
button[data-testid="stBaseButton-primary"]:hover,
button[data-testid="baseButton-primary"]:hover,
.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button:hover {
  background-color: var(--color-black) !important;
  box-shadow: none !important;
}
/* Outline Secondary Button: transparent, 1px solid charcoal, 0px radius */
button[data-testid="stBaseButton-secondary"],
button[data-testid="baseButton-secondary"],
.stButton > button[kind="secondary"] {
  background-color: transparent !important;
  color: var(--color-charcoal) !important;
  border: 1px solid var(--color-charcoal) !important;
  border-radius: 0px !important;
  padding: 8px 16px !important;
  min-height: 40px !important;
  font-size: 14px !important;
  font-weight: 700 !important;
  box-shadow: none !important;
}
button[data-testid="stBaseButton-secondary"] *,
button[data-testid="baseButton-secondary"] *,
.stButton > button[kind="secondary"] * {
  color: var(--color-charcoal) !important;
  font-size: 14px !important;
  font-weight: 700 !important;
}
button[data-testid="stBaseButton-secondary"]:hover,
button[data-testid="baseButton-secondary"]:hover,
.stButton > button[kind="secondary"]:hover {
  background-color: var(--color-charcoal) !important;
  color: var(--color-parchment) !important;
}
button[data-testid="stBaseButton-secondary"]:hover *,
button[data-testid="baseButton-secondary"]:hover *,
.stButton > button[kind="secondary"]:hover * {
  color: var(--color-parchment) !important;
}
/* Upload areas: parchment bg, 1px dashed rgba(51,51,51,0.4), 0px radius, centered outline Upload button */
[data-testid="stFileUploader"] { padding: 0 !important; }
[data-testid="stFileUploaderDropzone"] {
  background-color: var(--color-parchment) !important;
  border: 1px dashed var(--color-border-dashed) !important;
  border-radius: 0px !important;
  padding: 24px 16px !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 12px !important;
  text-align: center !important;
  box-shadow: none !important;
}
[data-testid="stFileUploaderDropzone"]:hover {
  border-color: var(--color-charcoal) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  margin-right: 0 !important;
  color: var(--color-charcoal) !important;
  font-size: 14px !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div > span {
  font-size: 14px !important;
  color: var(--color-charcoal) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] small {
  font-size: 11px !important;
  color: var(--color-stone) !important;
}
[data-testid="stFileUploaderDropzone"] button {
  background-color: transparent !important;
  color: var(--color-charcoal) !important;
  border: 1px solid var(--color-charcoal) !important;
  border-radius: 0px !important;
  font-size: 14px !important;
  font-weight: 700 !important;
  padding: 8px 20px !important;
  min-height: 38px !important;
  box-shadow: none !important;
}
[data-testid="stFileUploaderDropzone"] button:hover {
  background-color: var(--color-charcoal) !important;
  color: var(--color-parchment) !important;
}
.upload-slot-header {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin-bottom: 10px;
}
.upload-slot-icon {
  color: var(--color-charcoal);
  margin-top: 2px;
  flex-shrink: 0;
}
.upload-slot-title {
  font-size: 14px;
  font-weight: 700;
  color: var(--color-charcoal);
  line-height: 1.4;
}
.upload-slot-req {
  color: var(--color-umber);
  font-weight: 700;
  margin-left: 3px;
}
.upload-slot-helper {
  font-size: 14px;
  color: var(--color-stone);
  line-height: 1.45;
  margin-top: 2px;
}
.upload-preview-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 11px;
  font-weight: 700;
  color: var(--color-charcoal);
  border: 1px solid var(--color-charcoal);
  background: transparent;
  padding: 3px 8px;
  border-radius: 0px;
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
/* Square Progress Steps (0px radius, 1px charcoal borders, filled charcoal square for step 1, thin 1px lines) */
.step-flow {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 16px 0;
  margin: 16px 0 20px;
  border-top: 1px solid var(--color-border);
  border-bottom: 1px solid var(--color-border);
}
.step-flow-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  font-weight: 400;
  color: var(--color-stone);
}
.step-flow-item.step-current {
  font-weight: 700;
  color: var(--color-charcoal);
}
.step-sq {
  width: 24px;
  height: 24px;
  border-radius: 0px;
  border: 1px solid var(--color-charcoal);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 700;
  background: transparent;
  color: var(--color-charcoal);
  flex-shrink: 0;
}
.step-flow-item.step-current .step-sq {
  background: var(--color-charcoal);
  color: var(--color-parchment);
}
.step-sep {
  flex: 1;
  height: 1px;
  background: var(--color-border);
  min-width: 16px;
}
/* Flat Tags & Cards (0px radius, 1px rgba(51,51,51,0.2) border, transparent bg) */
.v2-pill, .formulary-tag {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border-radius: 0px;
  font-size: 11px;
  font-weight: 700;
  background: transparent;
  border: 1px solid var(--color-border);
  color: var(--color-charcoal);
  letter-spacing: 0.04em;
  text-transform: uppercase;
  white-space: nowrap;
}
.pill-lavender, .pill-lightblue, .pill-green, .pill-red {
  background: transparent;
  border: 1px solid var(--color-border);
  color: var(--color-charcoal);
}
.formulary-accent {
  color: var(--color-umber);
}
.v2-card, .v2-card-active {
  background: var(--color-parchment);
  border: 1px solid var(--color-border);
  border-radius: 0px;
  padding: 24px;
  margin-bottom: 16px;
  box-shadow: none;
}
.v2-card-active {
  border-color: var(--color-charcoal);
}
.trust-microcopy {
  font-size: 14px;
  color: var(--color-stone);
  margin-top: 12px;
  line-height: 1.5;
}
.photo-placeholder-box {
  background: var(--color-parchment);
  border: 1px dashed var(--color-border-dashed);
  border-radius: 0px;
  min-height: 160px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: var(--color-stone);
  font-size: 14px;
}
/* Quiet Stone disclaimer paragraph with 1px top border below the form */
.disclaimer-bar {
  margin-top: 60px;
  padding-top: 20px;
  border-top: 1px solid var(--color-border);
  color: var(--color-stone);
  font-size: 14px;
  line-height: 1.6;
}
.disclaimer-bar strong {
  color: var(--color-charcoal);
  font-weight: 700;
}
@media (max-width: 780px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-left: 20px !important;
    padding-right: 20px !important;
  }
  div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {
    padding: 14px 20px 18px !important;
  }
  .formulary-hero { margin: 36px auto 36px; }
  .step-flow { flex-direction: column; align-items: flex-start; gap: 10px; }
  .step-sep { display: none; }
}
</style>"""
    st.markdown(css, unsafe_allow_html=True)


def _brand_html() -> str:
    return (
        '<div class="mwr-topbar-brand">'
        '<span>Medicine Waste Reduction</span>'
        '<span class="mwr-brand-sub">MedLoop</span>'
        '</div>'
    )


def render_topbar(right_status: str | None = None) -> None:
    """Render the flat Carbon (#252525) top navigation bar."""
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
                    f'<span class="mwr-role-pill">{right_status or "Admin: review queue"}</span></div>',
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
                    f'<span class="mwr-role-pill">{right_status or "Signed in as Driver"}</span></div>',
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
                    f'<span class="mwr-role-pill">{right_status or "Signed in as User"}</span></div>',
                    unsafe_allow_html=True,
                )
            with cols[7]:
                if st.button("Log out", key="nav_logout_user"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")


def status_pill(status: str) -> str:
    return f'<span class="v2-pill">{status}</span>'


def render_disclaimer() -> None:
    """Render a quiet 14px Stone paragraph with a 1px top border below the form."""
    st.markdown(
        '<div class="disclaimer-bar">'
        '<strong>Disclaimer:</strong> Medicine Waste Reduction does not provide medical advice or guarantee '
        'suitability for any person. Only unopened, factory-sealed, in-date medicines in original packaging are accepted; '
        'every pack is reviewed by an admin before listing and again at pickup.'
        '</div>',
        unsafe_allow_html=True,
    )
