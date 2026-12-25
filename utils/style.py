"""Shared design system using the exact 5-color palette: #FFFFFF, #EAEAEE, #96B5D8, #346EAA, #000000."""

from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st

from utils.auth import get_current_user, logout_user, open_login_popup

_LOGO_SVG_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.svg"

ICON_CAMERA_SVG = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.6" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">'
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
    """Inject Inter typography and the 5-color clinical blue palette."""
    st.markdown(
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">',
        unsafe_allow_html=True,
    )
    css = """<style>
:root {
  --color-white: #FFFFFF;
  --color-bg: #EAEAEE;
  --color-sky: #96B5D8;
  --color-blue: #346EAA;
  --color-black: #000000;
  --color-muted: #4A4A52;
  --color-border: rgba(0, 0, 0, 0.16);
  --color-border-dashed: rgba(52, 110, 170, 0.55);
}
html, body, .stApp, [class*="css"],
h1, h2, h3, h4, h5, h6,
p, li, span:not([data-testid="stIconMaterial"]):not([class*="material"]):not([translate="no"]), label, div, button, input, select, textarea,
[data-testid="stMarkdownContainer"],
[data-baseweb="select"],
[data-baseweb="select"] *,
[data-testid="stSelectbox"] *,
table, th, td,
[data-testid="stDataFrame"],
[data-testid="stDataFrame"] * {
  font-family: Inter, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif !important;
  font-style: normal !important;
  box-shadow: none !important;
}
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined,
.material-icons,
[data-baseweb="input"] button span,
span[translate="no"] {
  font-family: "Material Symbols Rounded", "Material Symbols Outlined", "Material Icons" !important;
}
strong, b {
  font-weight: 600 !important;
}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--color-bg) !important;
  color: var(--color-black) !important;
  font-size: 14px !important;
  line-height: 1.6 !important;
  overflow-x: hidden !important;
}
p, li {
  font-size: 14px;
  line-height: 1.6;
  color: var(--color-black);
}
/* Hide Streamlit default header, menu, and footer */
#MainMenu, footer, [data-testid="stFooter"], [data-testid="stToolbar"],
[data-testid="stDecoration"], header[data-testid="stHeader"] {
  display: none !important;
  visibility: hidden !important;
}
/* Centered 1100px container with 64px desktop side padding (20px on mobile) */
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
/* Site logo header bar at top left of every page */
[data-testid="stElementContainer"]:has(.mwr-site-header),
[data-testid="stMarkdown"]:has(.mwr-site-header),
[data-testid="stMarkdownContainer"]:has(.mwr-site-header) {
  margin: 0 !important;
  padding: 0 !important;
}
.mwr-site-header {
  display: flex;
  align-items: center;
  gap: 14px;
  background: var(--color-white) !important;
  padding: 14px 64px !important;
  width: 100vw !important;
  max-width: 100vw !important;
  margin-left: calc(50% - 50vw) !important;
  margin-right: calc(50% - 50vw) !important;
  box-sizing: border-box !important;
  position: relative;
  z-index: 1000;
}
.mwr-site-header-logo {
  height: 56px !important;
  width: 56px !important;
  flex-shrink: 0;
  display: block;
}
.mwr-site-header-text {
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-width: 0;
}
.mwr-site-header-title {
  font-size: 20px !important;
  font-weight: 700 !important;
  color: #000000 !important;
  line-height: 1.2 !important;
  margin: 0 !important;
}
.mwr-site-header-sub {
  font-size: 14px !important;
  font-weight: 500 !important;
  color: #346EAA !important;
  line-height: 1.3 !important;
  margin: 2px 0 0 !important;
}
/* Pure Black (#000000) full-bleed top navigation bar */
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {
  background: var(--color-black) !important;
  padding: 18px 64px 24px !important;
  align-items: center !important;
  position: sticky;
  top: 0;
  z-index: 999;
  width: 100vw !important;
  max-width: 100vw !important;
  margin-left: calc(50% - 50vw) !important;
  margin-right: calc(50% - 50vw) !important;
  border-bottom: 2px solid var(--color-blue) !important;
}
.mwr-topbar-brand {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  color: var(--color-white) !important;
  font-size: 20px;
  font-weight: 600;
  line-height: 1.2;
  letter-spacing: 0;
  white-space: nowrap;
  padding-bottom: 6px;
}
.mwr-brand-sub {
  font-size: 13px;
  font-weight: 600;
  color: var(--color-black);
  background: var(--color-sky);
  padding: 3px 10px;
  border-radius: 0px;
  letter-spacing: 0;
  text-transform: none;
}
.mwr-role-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: transparent;
  border: 1px solid var(--color-sky);
  color: var(--color-white) !important;
  font-size: 13px;
  font-weight: 600;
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
  color: var(--color-white) !important;
  font-size: 14px !important;
  font-weight: 400 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"]:hover p {
  color: var(--color-sky) !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][aria-current="page"] p {
  color: var(--color-sky) !important;
  font-weight: 600 !important;
  text-decoration: underline !important;
  text-underline-offset: 6px !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] {
  background: var(--color-blue) !important;
  padding: 5px 14px !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) a[data-testid="stPageLink-NavLink"][href*="Login"] p {
  color: var(--color-white) !important;
  font-weight: 600 !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button {
  min-height: 32px !important;
  height: 32px !important;
  padding: 0 14px !important;
  border-radius: 0px !important;
  background: transparent !important;
  color: var(--color-white) !important;
  border: 1px solid var(--color-sky) !important;
  font-size: 13px !important;
  font-weight: 600 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .stButton > button * {
  padding: 0 !important;
  margin: 0 !important;
  border: none !important;
  background: transparent !important;
  min-height: 0 !important;
  height: auto !important;
  line-height: 1 !important;
  color: var(--color-white) !important;
  font-size: 13px !important;
  font-weight: 600 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) .st-key-nav_open_login button {
  background: var(--color-blue) !important;
  border-color: var(--color-blue) !important;
  color: var(--color-white) !important;
}
/* Blur backdrop behind login popup dialog */
div[data-testid="stDialog"] {
  backdrop-filter: blur(8px) !important;
  -webkit-backdrop-filter: blur(8px) !important;
  background-color: rgba(0, 0, 0, 0.35) !important;
}
div[data-testid="stDialog"] [role="dialog"] {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 12px !important;
}
/* Typography */
h1, .formulary-headline {
  font-family: Inter, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif !important;
  font-weight: 600 !important;
  font-size: 31px !important;
  line-height: 1.33 !important;
  color: var(--color-black) !important;
}
h2 {
  font-family: Inter, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif !important;
  font-size: 24px !important;
  font-weight: 600 !important;
  color: var(--color-black) !important;
}
h3 {
  font-family: Inter, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif !important;
  font-size: 18px !important;
  font-weight: 600 !important;
  color: var(--color-blue) !important;
}
.formulary-hero {
  text-align: center;
  max-width: 640px;
  margin: 56px auto 48px;
}
.formulary-subtitle {
  margin: 12px auto 16px;
  font-size: 14px;
  line-height: 1.6;
  color: var(--color-muted);
  font-weight: 400;
}
/* Symmetrical two-column white cards on #EAEAEE background */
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
  background: var(--color-white) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  padding: 24px !important;
  flex: 1 1 auto;
}
/* Labels */
.stTextInput label, .stNumberInput label, .stSelectbox label, .stDateInput label, .stTextArea label {
  margin-bottom: 8px !important;
}
.stTextInput label p, .stNumberInput label p, .stSelectbox label p, .stDateInput label p, .stTextArea label p {
  font-size: 17px !important;
  font-weight: 600 !important;
  color: var(--color-black) !important;
  line-height: 1.4 !important;
}
/* White inputs with soft border and #346EAA focus border */
.stTextInput [data-baseweb="input"],
.stTextArea [data-baseweb="textarea"],
.stSelectbox [data-baseweb="select"] > div {
  background-color: var(--color-white) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  min-height: 46px !important;
}
.stTextInput input, .stTextArea textarea {
  background-color: var(--color-white) !important;
  color: var(--color-black) !important;
  font-size: 14px !important;
  padding: 12px 16px !important;
  border-radius: 0px !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
  color: var(--color-muted) !important;
  opacity: 1 !important;
}
.stTextInput [data-baseweb="input"]:focus-within,
.stTextArea [data-baseweb="textarea"]:focus-within,
.stSelectbox [data-baseweb="select"] > div:focus-within,
[data-testid="stNumberInputContainer"]:focus-within {
  border: 1.5px solid var(--color-blue) !important;
}
/* Unified flat quantity stepper */
[data-testid="stNumberInputContainer"] {
  background-color: var(--color-white) !important;
  border: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  min-height: 46px !important;
  overflow: hidden !important;
}
[data-testid="stNumberInputContainer"] [data-baseweb="input"] {
  background-color: var(--color-white) !important;
  border: none !important;
}
[data-testid="stNumberInputContainer"] input {
  background-color: var(--color-white) !important;
  color: var(--color-black) !important;
  font-size: 14px !important;
  padding: 12px 16px !important;
}
[data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"] {
  background-color: var(--color-white) !important;
  color: var(--color-black) !important;
  border: none !important;
  border-left: 1px solid var(--color-border) !important;
  border-radius: 0px !important;
  width: 40px !important;
}
[data-testid="stNumberInputStepDown"]:hover,
[data-testid="stNumberInputStepUp"]:hover {
  background-color: var(--color-blue) !important;
  color: var(--color-white) !important;
}
/* Primary Button: #346EAA with #FFFFFF text, #000000 hover */
button[data-testid="stBaseButton-primary"],
button[data-testid="baseButton-primary"],
.stButton > button[kind="primary"],
.stFormSubmitButton > button {
  background-color: var(--color-blue) !important;
  color: var(--color-white) !important;
  padding: 12px 24px !important;
  min-height: 46px !important;
  width: 100% !important;
  border: none !important;
  border-radius: 0px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
button[data-testid="stBaseButton-primary"] *,
button[data-testid="baseButton-primary"] *,
.stButton > button[kind="primary"] *,
.stFormSubmitButton > button * {
  color: var(--color-white) !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
button[data-testid="stBaseButton-primary"]:hover,
button[data-testid="baseButton-primary"]:hover,
.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button:hover {
  background-color: var(--color-black) !important;
}
/* Outline Secondary Button */
button[data-testid="stBaseButton-secondary"],
button[data-testid="baseButton-secondary"],
.stButton > button[kind="secondary"] {
  background-color: var(--color-white) !important;
  color: var(--color-blue) !important;
  border: 1.5px solid var(--color-blue) !important;
  border-radius: 0px !important;
  padding: 8px 16px !important;
  min-height: 40px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
button[data-testid="stBaseButton-secondary"] *,
button[data-testid="baseButton-secondary"] *,
.stButton > button[kind="secondary"] * {
  color: var(--color-blue) !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
button[data-testid="stBaseButton-secondary"]:hover,
button[data-testid="baseButton-secondary"]:hover,
.stButton > button[kind="secondary"]:hover {
  background-color: var(--color-blue) !important;
  color: var(--color-white) !important;
}
button[data-testid="stBaseButton-secondary"]:hover *,
button[data-testid="baseButton-secondary"]:hover *,
.stButton > button[kind="secondary"]:hover * {
  color: var(--color-white) !important;
}
/* Upload zones */
[data-testid="stFileUploader"] { padding: 0 !important; }
[data-testid="stFileUploaderDropzone"] {
  background-color: var(--color-bg) !important;
  border: 1.5px dashed var(--color-border-dashed) !important;
  border-radius: 0px !important;
  padding: 24px 16px !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 12px !important;
  text-align: center !important;
}
[data-testid="stFileUploaderDropzone"]:hover {
  background-color: rgba(150, 181, 216, 0.25) !important;
  border-color: var(--color-blue) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  margin-right: 0 !important;
  color: var(--color-black) !important;
  font-size: 14px !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] > div > span {
  font-size: 14px !important;
  color: var(--color-black) !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] small {
  font-size: 11px !important;
  color: var(--color-muted) !important;
}
[data-testid="stFileUploaderDropzone"] button {
  background-color: var(--color-white) !important;
  color: var(--color-blue) !important;
  border: 1.5px solid var(--color-blue) !important;
  border-radius: 0px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  padding: 8px 20px !important;
  min-height: 38px !important;
}
[data-testid="stFileUploaderDropzone"] button:hover {
  background-color: var(--color-blue) !important;
  color: var(--color-white) !important;
}
.upload-slot-header {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin-bottom: 10px;
}
.upload-slot-icon {
  color: var(--color-blue);
  margin-top: 2px;
  flex-shrink: 0;
}
.upload-slot-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-black);
  line-height: 1.4;
}
.upload-slot-req {
  color: var(--color-blue);
  font-weight: 600;
  margin-left: 3px;
}
.upload-slot-helper {
  font-size: 14px;
  color: var(--color-muted);
  line-height: 1.45;
  margin-top: 2px;
}
.upload-preview-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  font-weight: 600;
  color: var(--color-white);
  background: var(--color-blue);
  padding: 3px 10px;
  border-radius: 0px;
  margin-bottom: 8px;
  text-transform: none;
  letter-spacing: 0;
}
/* Progress Steps */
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
  color: var(--color-muted);
}
.step-flow-item.step-current {
  font-weight: 600;
  color: var(--color-black);
}
.step-sq {
  width: 24px;
  height: 24px;
  border-radius: 0px;
  border: 1px solid var(--color-blue);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 600;
  background: var(--color-white);
  color: var(--color-blue);
  flex-shrink: 0;
}
.step-flow-item.step-current .step-sq {
  background: var(--color-blue);
  color: var(--color-white);
}
.step-sep {
  flex: 1;
  height: 1px;
  background: var(--color-border);
  min-width: 16px;
}
/* Tags & Cards */
.v2-pill, .formulary-tag {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 5px 13px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 600;
  background: rgba(150, 181, 216, 0.25);
  border: 1px solid var(--color-sky);
  color: var(--color-black);
  letter-spacing: 0;
  text-transform: none;
  white-space: nowrap;
}
.pill-green {
  background: var(--color-blue);
  border-color: var(--color-blue);
  color: var(--color-white);
}
.pill-red {
  background: var(--color-black);
  border-color: var(--color-black);
  color: var(--color-white);
}
.v2-card, .v2-card-active {
  background: var(--color-white);
  border: 1px solid var(--color-border);
  border-radius: 20px;
  padding: 26px 28px;
  margin-bottom: 18px;
  min-height: 152px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05) !important;
}
.v2-card-active {
  border: 1.5px solid var(--color-blue);
  border-left: 4px solid var(--color-blue);
}
.trust-microcopy {
  font-size: 14px;
  color: var(--color-muted);
  margin-top: 12px;
  line-height: 1.5;
}
.photo-placeholder-box {
  background: var(--color-bg);
  border: 1.5px dashed var(--color-border-dashed);
  border-radius: 0px;
  min-height: 160px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: var(--color-muted);
  font-size: 14px;
}
/* Quiet disclaimer below the form */
.disclaimer-bar {
  margin-top: 56px;
  padding-top: 20px;
  border-top: 1px solid var(--color-border);
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}
.disclaimer-bar strong {
  color: var(--color-black);
  font-weight: 600;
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
  .mwr-site-header {
    padding: 12px 16px !important;
    gap: 12px;
  }
  .formulary-hero { margin: 36px auto 36px; }
  .step-flow { flex-direction: column; align-items: flex-start; gap: 10px; }
  .step-sep { display: none; }
}
</style>"""
    st.markdown(css, unsafe_allow_html=True)


def _logo_data_uri() -> str:
    svg_bytes = _LOGO_SVG_PATH.read_bytes()
    b64 = base64.b64encode(svg_bytes).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"


def render_site_header() -> None:
    """Render the shared top-left site logo and title header on every page."""
    st.markdown(
        f'<div class="mwr-site-header">'
        f'<img class="mwr-site-header-logo" src="{_logo_data_uri()}" alt="Medicine Waste Reduction logo" />'
        f'<div class="mwr-site-header-text">'
        f'<div class="mwr-site-header-title">Medicine Waste Reduction</div>'
        f'<div class="mwr-site-header-sub">&amp; Donation Platform</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _brand_html() -> str:
    return (
        '<div class="mwr-topbar-brand">'
        '<span>Medicine Waste Reduction</span>'
        '<span class="mwr-brand-sub">MedLoop</span>'
        '</div>'
    )


def render_topbar(right_status: str | None = None) -> None:
    """Render the shared site header and the Pure Black (#000000) top navigation bar."""
    render_site_header()
    user = get_current_user()

    if user is None:
        cols = st.columns([4.65, 0.92, 0.68, 0.56, 0.72], gap="small")
        with cols[0]:
            st.markdown(_brand_html(), unsafe_allow_html=True)
        with cols[1]:
            st.page_link("app.py", label="How it works")
        with cols[2]:
            st.page_link("pages/1_Donate.py", label="Donate")
        with cols[3]:
            st.page_link("pages/2_Buy.py", label="Buy")
        with cols[4]:
            if st.button("Log in", key="nav_open_login"):
                st.session_state["show_signup"] = True
                st.switch_page("pages/0_Login.py")
    else:
        role = user["role"]
        if role in ("admin", "master_admin"):
            cols = st.columns([3.1, 0.9, 1.0, 0.95, 1.3, 0.68], gap="small")
            with cols[0]:
                st.markdown(_brand_html(), unsafe_allow_html=True)
            with cols[1]:
                st.page_link("app.py", label="How it works")
            with cols[2]:
                st.page_link("pages/5_Admin.py", label="Review queue")
            with cols[3]:
                st.page_link("pages/4_Dashboard.py", label="Dashboard", icon=":material/dashboard:")
            with cols[4]:
                default_badge = "Master Admin" if role == "master_admin" else "Admin: review queue"
                st.markdown(
                    f'<div style="display:flex; justify-content:flex-end;">'
                    f'<span class="mwr-role-pill">{right_status or default_badge}</span></div>',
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
            cols = st.columns([3.64, 0.9, 0.68, 0.56, 0.88, 1.15, 0.68], gap="small")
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
                st.markdown(
                    f'<div style="display:flex; justify-content:flex-end;">'
                    f'<span class="mwr-role-pill">{right_status or "Signed in as User"}</span></div>',
                    unsafe_allow_html=True,
                )
            with cols[6]:
                if st.button("Log out", key="nav_logout_user"):
                    logout_user()
                    st.switch_page("pages/0_Login.py")


def status_pill(status: str) -> str:
    cls = {
        "Approved": "pill-green",
        "Admin approved": "pill-green",
        "Delivered": "pill-green",
        "Rejected": "pill-red",
        "Held": "pill-red",
    }.get(status, "")
    return f'<span class="v2-pill {cls}">{status}</span>'


def render_disclaimer() -> None:
    """Render a quiet 14px paragraph with a 1px top border below the form."""
    st.markdown(
        '<div class="disclaimer-bar">'
        '<strong>Disclaimer:</strong> Medicine Waste Reduction does not provide medical advice or guarantee '
        'suitability for any person. Only unopened, factory-sealed, in-date medicines in original packaging are accepted; '
        'every pack is reviewed by an admin before listing and again at pickup.'
        '</div>',
        unsafe_allow_html=True,
    )
