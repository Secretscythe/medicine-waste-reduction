"""Session-based authentication & role-based access control (User, Driver, Admin)."""

from __future__ import annotations

from typing import Any
import uuid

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
    shine_title: bool = False,
    play_intro: bool = True,
) -> None:
    """Render a calm, helpful signed-out page with steps and Login/Create Account CTAs."""
    _inject_gate_css(key_prefix)

    if shine_title:
        if play_intro:
            sid = uuid.uuid4().hex[:8]
            st.markdown(
                f"""<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
    background-color: #EAEAEE !important;
    animation: pageToBlue_{sid} 0.9s ease 1.6s forwards !important;
}}
.shine-title-{sid} {{
    width: fit-content;
    font-size: 42px;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.025em;
    background: linear-gradient(110deg,
        #000 43%, #444 47%, #fff 50%, #444 53%, #000 57%)
        100% 0 / 250% 100% no-repeat;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent !important;
    -webkit-text-fill-color: transparent !important;
    margin: 0 0 8px;
    animation: wipe_{sid} 1.8s cubic-bezier(.45, 0, .25, 1) 0.4s forwards,
               glow_{sid} 2.4s ease-in-out 1.3s,
               titleToWhite_{sid} 0.6s ease 1.85s forwards;
}}
.gate-subtitle {{
    animation: subToLight_{sid} 0.9s ease 1.6s forwards !important;
}}
.gate-disclaimer {{
    animation: discToLight_{sid} 0.9s ease 1.6s forwards !important;
}}
.gate-panel,
.st-key-{key_prefix}_cta_panel {{
    animation: panelBorder_{sid} 0.9s ease 1.6s forwards !important;
}}
@keyframes wipe_{sid} {{
    to {{ background-position: 0 0; }}
}}
@keyframes glow_{sid} {{
    0%, 100% {{ filter: drop-shadow(0 0 0 transparent); }}
    40% {{ filter: drop-shadow(0 0 10px rgba(150, 181, 216, 0.85)); }}
}}
@keyframes pageToBlue_{sid} {{
    from {{ background-color: #EAEAEE; }}
    to {{ background-color: #346EAA; }}
}}
@keyframes titleToWhite_{sid} {{
    from {{ color: transparent; -webkit-text-fill-color: transparent; }}
    to {{ color: #FFFFFF; -webkit-text-fill-color: #FFFFFF; }}
}}
@keyframes subToLight_{sid} {{
    from {{ color: #4A5560; }}
    to {{ color: rgba(255, 255, 255, 0.88); }}
}}
@keyframes discToLight_{sid} {{
    from {{ color: #5B6770; border-top-color: #D5D7DD; }}
    to {{ color: rgba(255, 255, 255, 0.82); border-top-color: rgba(255, 255, 255, 0.28); }}
}}
@keyframes panelBorder_{sid} {{
    from {{ border-color: #D5D7DD; }}
    to {{ border-color: rgba(255, 255, 255, 0.35); }}
}}
</style>
<div class="gate-header">
<div class="shine-title-{sid}" role="heading" aria-level="1">{page_title}</div>
<p class="gate-subtitle">{subtitle}</p>
</div>""",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
    background: #346EAA !important;
}}
.shine-title-static {{
    width: fit-content;
    font-size: 42px;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.025em;
    color: #FFFFFF !important;
    margin: 0 0 8px;
}}
.gate-subtitle {{
    color: rgba(255, 255, 255, 0.88) !important;
}}
.gate-disclaimer {{
    color: rgba(255, 255, 255, 0.82) !important;
    border-top-color: rgba(255, 255, 255, 0.28) !important;
}}
.gate-panel,
.st-key-{key_prefix}_cta_panel {{
    border-color: rgba(255, 255, 255, 0.35) !important;
}}
</style>
<div class="gate-header">
<div class="shine-title-static" role="heading" aria-level="1">{page_title}</div>
<p class="gate-subtitle">{subtitle}</p>
</div>""",
                unsafe_allow_html=True,
            )
    else:
        st.markdown(
            f'<div class="gate-header">'
            f'<div class="gate-title">{page_title}</div>'
            f'<p class="gate-subtitle">{subtitle}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )

    steps_html = "".join(
        f'<div class="gate-step">'
        f'<span class="gate-step-num">{idx}</span>'
        f'<div>'
        f'<div class="gate-step-title">{title}</div>'
        f'<p class="gate-step-desc">{desc}</p>'
        f'</div>'
        f'</div>'
        for idx, (title, desc) in enumerate(steps, start=1)
    )

    left_col, right_col = st.columns([1.35, 1.0], gap="medium")
    with left_col:
        st.markdown(
            f'<div class="gate-panel" style="height:100%;">'
            f'<div class="gate-heading">{steps_heading}</div>'
            f'<div class="gate-steps">{steps_html}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with right_col:
        with st.container(key=f"{key_prefix}_cta_panel"):
            st.markdown(
                f'<div class="gate-heading" style="margin-bottom:8px !important;">{cta_heading}</div>'
                f'<p class="gate-cta-body">{cta_body}</p>',
                unsafe_allow_html=True,
            )
            if st.button("Log in", key=f"{key_prefix}_login_btn", type="primary", use_container_width=True):
                st.session_state["login_mode"] = "user"
                st.session_state["show_signup"] = False
                st.switch_page("pages/0_Login.py")
            if st.button("Create an account", key=f"{key_prefix}_signup_btn", type="secondary", use_container_width=True):
                st.session_state["login_mode"] = "user"
                st.session_state["show_signup"] = True
                st.switch_page("pages/0_Login.py")
            if cta_note:
                st.markdown(f'<p class="gate-cta-note">{cta_note}</p>', unsafe_allow_html=True)

    if checklist_heading and checklist_items:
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

    if accept_text and reject_text:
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
