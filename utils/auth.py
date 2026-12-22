"""Session-based authentication & role-based access control (User, Driver, Admin)."""

from __future__ import annotations

import base64
from pathlib import Path
from typing import Any

import streamlit as st

from utils.db import get_user_by_email, verify_password


def get_current_user() -> dict[str, Any] | None:
    return st.session_state.get("auth_user")


def login_user(email: str, password: str, mode: str = "user") -> tuple[bool, str]:
    """Authenticate a user via bcrypt and verify login mode ('user' vs 'admin')."""
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["password_hash"]):
        return False, "Invalid email or password."

    if mode == "admin" and user["role"] != "admin":
        return False, "This account does not have Admin access. Switch to User login."
    if mode == "user" and user["role"] == "admin":
        return False, "Admin accounts must sign in using the Admin login toggle."

    st.session_state["auth_user"] = {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "role": user["role"],
    }
    return True, f"Signed in as {user['name']}."


def logout_user() -> None:
    st.session_state.pop("auth_user", None)


_DONATE_ILLUSTRATION_SVG = (
    '<svg viewBox="0 0 360 148" fill="none" xmlns="http://www.w3.org/2000/svg" '
    'style="display:block; width:100%; height:auto;" aria-hidden="true">'
    '<rect width="360" height="148" rx="6" fill="#F4F6FA"/>'
    # Sealed medicine box
    '<rect x="52" y="34" width="126" height="82" rx="8" fill="#FFFFFF" stroke="#D5D7DD" stroke-width="1.5"/>'
    '<rect x="52" y="34" width="32" height="82" rx="8" fill="#346EAA"/>'
    '<rect x="74" y="34" width="10" height="82" fill="#346EAA"/>'
    '<path d="M68 65V85M58 75H78" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>'
    '<rect x="98" y="54" width="64" height="8" rx="4" fill="#96B5D8"/>'
    '<rect x="98" y="70" width="46" height="6" rx="3" fill="#D5D7DD"/>'
    '<rect x="98" y="84" width="54" height="6" rx="3" fill="#E3E5EA"/>'
    # Blister pack beside it
    '<rect x="196" y="42" width="112" height="66" rx="10" fill="#FFFFFF" stroke="#96B5D8" stroke-width="1.5"/>'
    '<rect x="212" y="56" width="22" height="14" rx="7" fill="#96B5D8"/>'
    '<rect x="242" y="56" width="22" height="14" rx="7" fill="#96B5D8"/>'
    '<rect x="272" y="56" width="22" height="14" rx="7" fill="#96B5D8"/>'
    '<rect x="212" y="80" width="22" height="14" rx="7" fill="#346EAA"/>'
    '<rect x="242" y="80" width="22" height="14" rx="7" fill="#346EAA"/>'
    '<rect x="272" y="80" width="22" height="14" rx="7" fill="#96B5D8"/>'
    # Small verified check badge
    '<circle cx="174" cy="36" r="13" fill="#346EAA"/>'
    '<polyline points="168.5 36.2 172.3 40 180 32.5" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)

_GATE_CHECK_SVG = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#346EAA" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)


def _inject_gate_css(key_prefix: str) -> None:
    st.markdown(
        f"""<style>
.block-container,
[data-testid="stMainBlockContainer"] {{
  max-width: 1100px !important;
  padding-top: 0 !important;
  padding-bottom: 48px !important;
  padding-left: 40px !important;
  padding-right: 40px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  box-sizing: border-box !important;
}}
.gate-header {{
  margin: 32px 0 24px;
}}
.gate-title {{
  font-size: 28px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  letter-spacing: -0.01em !important;
  color: #000000 !important;
  margin: 0 0 8px !important;
}}
.gate-subtitle {{
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}}
.gate-panel,
.st-key-{key_prefix}_cta_panel {{
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 24px !important;
  box-shadow: none !important;
  box-sizing: border-box !important;
}}
.st-key-{key_prefix}_cta_panel {{
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}}
.st-key-{key_prefix}_cta_panel [data-testid="stVerticalBlock"] {{
  gap: 12px !important;
}}
.gate-heading {{
  font-size: 18px !important;
  font-weight: 600 !important;
  line-height: 1.35 !important;
  color: #000000 !important;
  margin: 0 0 16px !important;
  letter-spacing: 0 !important;
}}
.gate-steps {{
  display: flex;
  flex-direction: column;
  gap: 20px;
}}
.gate-step {{
  display: flex;
  align-items: flex-start;
  gap: 14px;
}}
.gate-timeline {{
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 24px;
  padding-left: 24px;
}}
.gate-timeline::before {{
  content: "";
  position: absolute;
  left: 5px;
  top: 8px;
  bottom: 8px;
  width: 2px;
  background: #96B5D8;
}}
.gate-timeline-step {{
  position: relative;
}}
.gate-timeline-dot {{
  position: absolute;
  left: -24px;
  top: 5px;
  width: 12px;
  height: 12px;
  border-radius: 999px;
  background: #346EAA;
  border: 2px solid #FFFFFF;
  box-sizing: border-box;
}}
.gate-timeline-title {{
  font-size: 16px !important;
  font-weight: 600 !important;
  line-height: 1.35 !important;
  color: #000000 !important;
  margin: 0 0 4px !important;
}}
.gate-open-col {{
  padding: 4px 12px 0 0;
}}
.gate-inline-notes {{
  margin-top: 28px;
  padding-top: 20px;
  border-top: 1px solid #D5D7DD;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.gate-inline-note {{
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}}
.gate-inline-note strong {{
  color: #000000 !important;
  font-weight: 600 !important;
}}
.gate-image-wrap {{
  border: 1px solid #E3E5EA;
  border-radius: 8px;
  overflow: hidden;
  background: #F4F6FA;
  margin-bottom: 16px;
}}
.gate-image-wrap img {{
  display: block;
  width: 100%;
  height: 164px;
  object-fit: cover;
}}
.gate-step-num {{
  width: 28px;
  height: 28px;
  border-radius: 999px;
  background: #346EAA;
  color: #FFFFFF !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 1px;
  font-variant-numeric: tabular-nums;
}}
.gate-step-title {{
  font-size: 15px !important;
  font-weight: 600 !important;
  line-height: 1.4 !important;
  color: #000000 !important;
  margin: 0 0 4px !important;
}}
.gate-step-desc {{
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}}
.gate-cta-body {{
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 0 8px !important;
}}
.gate-cta-note {{
  font-size: 13px !important;
  font-weight: 400 !important;
  line-height: 1.4 !important;
  color: #5B6770 !important;
  margin: 4px 0 0 !important;
}}
.st-key-{key_prefix}_cta_panel button[data-testid="stBaseButton-primary"],
.st-key-{key_prefix}_cta_panel button[data-testid="baseButton-primary"],
.st-key-{key_prefix}_cta_panel .stButton > button[kind="primary"] {{
  background: #346EAA !important;
  color: #FFFFFF !important;
  border: 2px solid #346EAA !important;
  border-radius: 8px !important;
  height: 46px !important;
  min-height: 46px !important;
  width: 100% !important;
  font-size: 15px !important;
  font-weight: 600 !important;
  padding: 0 16px !important;
  box-shadow: none !important;
}}
.st-key-{key_prefix}_cta_panel button[data-testid="stBaseButton-primary"]:hover,
.st-key-{key_prefix}_cta_panel button[data-testid="baseButton-primary"]:hover,
.st-key-{key_prefix}_cta_panel .stButton > button[kind="primary"]:hover {{
  background: #000000 !important;
  border-color: #000000 !important;
}}
.st-key-{key_prefix}_cta_panel button[data-testid="stBaseButton-secondary"],
.st-key-{key_prefix}_cta_panel button[data-testid="baseButton-secondary"],
.st-key-{key_prefix}_cta_panel .stButton > button[kind="secondary"] {{
  background: #FFFFFF !important;
  color: #346EAA !important;
  border: 2px solid #346EAA !important;
  border-radius: 8px !important;
  height: 46px !important;
  min-height: 46px !important;
  width: 100% !important;
  font-size: 15px !important;
  font-weight: 600 !important;
  padding: 0 16px !important;
  box-shadow: none !important;
}}
.st-key-{key_prefix}_cta_panel button[data-testid="stBaseButton-secondary"]:hover,
.st-key-{key_prefix}_cta_panel button[data-testid="baseButton-secondary"]:hover,
.st-key-{key_prefix}_cta_panel .stButton > button[kind="secondary"]:hover {{
  background: #346EAA !important;
  color: #FFFFFF !important;
}}
.st-key-{key_prefix}_cta_panel button[data-testid="stBaseButton-secondary"]:hover *,
.st-key-{key_prefix}_cta_panel button[data-testid="baseButton-secondary"]:hover *,
.st-key-{key_prefix}_cta_panel .stButton > button[kind="secondary"]:hover * {{
  color: #FFFFFF !important;
}}
.gate-section-gap {{
  height: 24px;
}}
.gate-checklist {{
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
}}
.gate-check-item {{
  display: flex;
  align-items: flex-start;
  gap: 10px;
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #2B333B !important;
}}
.gate-check-icon {{
  flex-shrink: 0;
  margin-top: 3px;
  display: inline-flex;
}}
.gate-accept-grid {{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
}}
.gate-accept-body {{
  font-size: 14px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}}
.gate-disclaimer {{
  margin-top: 32px;
  padding-top: 16px;
  border-top: 1px solid #D5D7DD;
  font-size: 13px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  color: #5B6770 !important;
}}
div[data-testid="stHorizontalBlock"]:has(.st-key-{key_prefix}_cta_panel) {{
  align-items: stretch !important;
  gap: 24px !important;
}}
@media (max-width: 768px) {{
  .block-container,
  [data-testid="stMainBlockContainer"] {{
    padding-left: 16px !important;
    padding-right: 16px !important;
  }}
  .gate-checklist,
  .gate-accept-grid {{
    grid-template-columns: 1fr;
    gap: 16px;
  }}
}}
</style>""",
        unsafe_allow_html=True,
    )


def render_signed_out_gate(
    page_title: str,
    subtitle: str,
    steps_heading: str,
    steps: list[tuple[str, str]],
    cta_heading: str,
    cta_body: str,
    cta_note: str | None = "Takes about two minutes.",
    checklist_heading: str | None = None,
    checklist_items: list[str] | None = None,
    accept_text: str | None = None,
    reject_text: str | None = None,
    show_disclaimer: bool = True,
    stop: bool = True,
    key_prefix: str = "gate",
    steps_style: str = "circles",
    cta_image_path: str | None = None,
    show_illustration: bool = False,
    open_layout: bool = False,
    return_page: str | None = None,
) -> None:
    """Render a calm, helpful signed-out page with steps and Login/Create Account CTAs."""
    _inject_gate_css(key_prefix)

    st.markdown(
        f'<div class="gate-header">'
        f'<div class="gate-title">{page_title}</div>'
        f'<p class="gate-subtitle">{subtitle}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if steps_style == "timeline":
        steps_inner = "".join(
            f'<div class="gate-timeline-step">'
            f'<span class="gate-timeline-dot"></span>'
            f'<div class="gate-timeline-title">{title}</div>'
            f'<p class="gate-step-desc">{desc}</p>'
            f'</div>'
            for title, desc in steps
        )
        steps_block = f'<div class="gate-timeline">{steps_inner}</div>'
    else:
        steps_inner = "".join(
            f'<div class="gate-step">'
            f'<span class="gate-step-num">{idx}</span>'
            f'<div>'
            f'<div class="gate-step-title">{title}</div>'
            f'<p class="gate-step-desc">{desc}</p>'
            f'</div>'
            f'</div>'
            for idx, (title, desc) in enumerate(steps, start=1)
        )
        steps_block = f'<div class="gate-steps">{steps_inner}</div>'

    inline_notes_html = ""
    if open_layout and (accept_text or reject_text):
        parts = []
        if accept_text:
            parts.append(f'<p class="gate-inline-note"><strong>We accept:</strong> {accept_text}</p>')
        if reject_text:
            parts.append(f'<p class="gate-inline-note"><strong>We can\'t accept:</strong> {reject_text}</p>')
        inline_notes_html = f'<div class="gate-inline-notes">{"".join(parts)}</div>'

    left_col, right_col = st.columns([1.3, 1.0], gap="large")
    with left_col:
        if open_layout:
            st.markdown(
                f'<div class="gate-open-col">'
                f'<div class="gate-heading">{steps_heading}</div>'
                f'{steps_block}'
                f'{inline_notes_html}'
                f'</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div class="gate-panel" style="height:100%;">'
                f'<div class="gate-heading">{steps_heading}</div>'
                f'{steps_block}'
                f'</div>',
                unsafe_allow_html=True,
            )

    with right_col:
        with st.container(key=f"{key_prefix}_cta_panel"):
            if cta_image_path and Path(cta_image_path).exists():
                raw_b64 = base64.b64encode(Path(cta_image_path).read_bytes()).decode("ascii")
                ext = Path(cta_image_path).suffix.lstrip(".").lower() or "png"
                mime = "jpeg" if ext in ("jpg", "jpeg") else ext
                st.markdown(
                    f'<div class="gate-image-wrap">'
                    f'<img src="data:image/{mime};base64,{raw_b64}" alt="Sealed medicine pack ready for donation" />'
                    f'</div>',
                    unsafe_allow_html=True,
                )
            elif show_illustration:
                st.markdown(
                    f'<div class="gate-image-wrap">{_DONATE_ILLUSTRATION_SVG}</div>',
                    unsafe_allow_html=True,
                )
            st.markdown(
                f'<div class="gate-heading" style="margin-bottom:8px !important;">{cta_heading}</div>'
                f'<p class="gate-cta-body">{cta_body}</p>',
                unsafe_allow_html=True,
            )
            if st.button("Log in", key=f"{key_prefix}_login_btn", type="primary", use_container_width=True):
                st.session_state["login_mode"] = "user"
                st.session_state["show_signup"] = False
                if return_page:
                    st.session_state["post_login_page"] = return_page
                st.switch_page("pages/0_Login.py")
            if st.button("Create an account", key=f"{key_prefix}_signup_btn", type="secondary", use_container_width=True):
                st.session_state["login_mode"] = "user"
                st.session_state["show_signup"] = True
                if return_page:
                    st.session_state["post_login_page"] = return_page
                st.switch_page("pages/0_Login.py")
            if cta_note:
                st.markdown(f'<p class="gate-cta-note">{cta_note}</p>', unsafe_allow_html=True)

    if not open_layout and checklist_heading and checklist_items:
        items_html = "".join(
            f'<div class="gate-check-item">'
            f'<span class="gate-check-icon">{_GATE_CHECK_SVG}</span>'
            f'<span>{item}</span>'
            f'</div>'
            for item in checklist_items
        )
        st.markdown(
            f'<div class="gate-section-gap"></div>'
            f'<div class="gate-panel">'
            f'<div class="gate-heading">{checklist_heading}</div>'
            f'<div class="gate-checklist">{items_html}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    if not open_layout and accept_text and reject_text:
        st.markdown(
            f'<div class="gate-section-gap"></div>'
            f'<div class="gate-accept-grid">'
            f'<div class="gate-panel">'
            f'<div class="gate-heading">We accept</div>'
            f'<p class="gate-accept-body">{accept_text}</p>'
            f'</div>'
            f'<div class="gate-panel">'
            f'<div class="gate-heading">We can\'t accept</div>'
            f'<p class="gate-accept-body">{reject_text}</p>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    if show_disclaimer:
        st.markdown(
            '<div class="gate-disclaimer">'
            'Medicine Waste Reduction does not provide medical advice or guarantee that a medicine '
            'suits any person. Every pack is reviewed by an admin before listing and again at pickup.'
            '</div>',
            unsafe_allow_html=True,
        )

    if stop:
        st.stop()


def render_admin_signed_out_gate() -> None:
    """Plain signed-out message for Admin page without exposing admin features."""
    _inject_gate_css("admin_gate")
    st.markdown('<div class="gate-section-gap"></div>', unsafe_allow_html=True)
    with st.container(key="admin_gate_cta_panel"):
        st.markdown(
            '<div class="gate-heading" style="margin-bottom:8px !important;">This page is for administrators</div>'
            '<p class="gate-cta-body">Sign in with an administrator account to continue.</p>',
            unsafe_allow_html=True,
        )
        if st.button("Go to Login", key="admin_gate_login_btn", type="primary"):
            st.session_state["login_mode"] = "admin"
            st.session_state["show_signup"] = False
            st.switch_page("pages/0_Login.py")
    st.stop()


def require_role(allowed_roles: tuple[str, ...], page_label: str) -> dict[str, Any]:
    """Block page access unless the signed-in user holds one of allowed_roles."""
    user = get_current_user()
    if user is None:
        st.warning(f"Please sign in to access **{page_label}**.")
        st.page_link("pages/0_Login.py", label="Go to Login →")
        st.stop()
    if user["role"] not in allowed_roles:
        st.error(
            f"Access restricted: **{page_label}** is only available to "
            f"{' or '.join(r.capitalize() for r in allowed_roles)} accounts. "
            f"You are currently signed in as **{user['role'].capitalize()}**."
        )
        st.page_link("pages/0_Login.py", label="Switch account on Login page →")
        st.stop()
    return user
