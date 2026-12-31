"""Session-based authentication & role-based access control (User, Driver, Admin)."""

from __future__ import annotations

from typing import Any
import uuid

import streamlit as st

from utils.db import (
    ADMIN_ROLES,
    create_password_reset_code,
    create_user,
    get_user_by_email,
    reset_password_with_code,
    verify_password,
)
from utils.email import send_password_reset_email


def get_current_user() -> dict[str, Any] | None:
    user = st.session_state.get("auth_user")
    if not user:
        return None
    # Refresh role from DB so newly approved/revoked roles take effect immediately
    fresh = get_user_by_email(user["email"])
    if fresh is None:
        st.session_state.pop("auth_user", None)
        return None
    if fresh["role"] != user["role"] or fresh["name"] != user["name"]:
        user = {
            "id": fresh["id"],
            "name": fresh["name"],
            "email": fresh["email"],
            "role": fresh["role"],
        }
        st.session_state["auth_user"] = user
    return user


def is_admin(user: dict[str, Any] | None) -> bool:
    return user is not None and user.get("role") in ADMIN_ROLES


def is_master_admin(user: dict[str, Any] | None) -> bool:
    return user is not None and user.get("role") == "master_admin"


def login_user(email: str, password: str, mode: str = "user") -> tuple[bool, str]:
    """Authenticate a user via bcrypt and verify login mode ('user' vs 'admin')."""
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["password_hash"]):
        return False, "Invalid email or password."

    if mode == "admin" and user["role"] not in ADMIN_ROLES:
        return False, "This account does not have Admin access. Switch to User login."
    if mode == "user" and user["role"] in ADMIN_ROLES:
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


@st.dialog("Sign in or create an account")
def _render_login_popup() -> None:
    view = st.session_state.get("login_popup_view", "choice")
    if "popup_login_mode" not in st.session_state:
        st.session_state["popup_login_mode"] = "user"

    if view == "choice":
        c1, c2 = st.columns(2, gap="medium")
        with c1:
            st.markdown(
                '<div style="font-size:16px; font-weight:600; color:#000000; margin-bottom:10px;">'
                'I have an account</div>',
                unsafe_allow_html=True,
            )
            if st.button("Log in", key="popup_choose_login", type="primary", use_container_width=True):
                st.session_state["login_popup_view"] = "login"
                st.rerun(scope="fragment")
        with c2:
            st.markdown(
                '<div style="font-size:16px; font-weight:600; color:#000000; margin-bottom:10px;">'
                "I'm new here</div>",
                unsafe_allow_html=True,
            )
            if st.button("Sign up", key="popup_choose_signup", type="secondary", use_container_width=True):
                st.session_state["login_popup_view"] = "signup"
                st.rerun(scope="fragment")

    elif view == "login":
        if st.button("Back", key="popup_login_back", type="secondary"):
            st.session_state["login_popup_view"] = "choice"
            st.rerun(scope="fragment")

        t1, t2 = st.columns(2, gap="small")
        is_user = st.session_state["popup_login_mode"] == "user"
        with t1:
            if st.button("User login", key="popup_mode_user", type="primary" if is_user else "secondary", use_container_width=True):
                st.session_state["popup_login_mode"] = "user"
                st.rerun(scope="fragment")
        with t2:
            if st.button("Admin login", key="popup_mode_admin", type="primary" if not is_user else "secondary", use_container_width=True):
                st.session_state["popup_login_mode"] = "admin"
                st.rerun(scope="fragment")

        with st.form("popup_login_form"):
            email = st.text_input("Email", placeholder="you@example.com", key="popup_login_email")
            password = st.text_input("Password", type="password", placeholder="Password", key="popup_login_pw")
            submitted = st.form_submit_button("Sign in", type="primary", use_container_width=True)
            if submitted:
                ok, msg = login_user(email, password, mode=st.session_state["popup_login_mode"])
                if ok:
                    st.session_state["login_popup_view"] = "choice"
                    st.rerun()
                else:
                    st.error(msg)

        if st.button("Forgot password?", key="popup_forgot_pw", type="tertiary"):
            st.session_state["login_popup_view"] = "forgot"
            st.session_state["popup_reset_email"] = ""
            st.rerun(scope="fragment")

    elif view == "forgot":
        if st.button("Back", key="popup_forgot_back", type="secondary"):
            st.session_state["login_popup_view"] = "login"
            st.session_state["popup_reset_email"] = ""
            st.rerun(scope="fragment")

        if not st.session_state.get("popup_reset_email"):
            with st.form("popup_forgot_form"):
                req_email = st.text_input("Email", placeholder="you@example.com", key="popup_forgot_email")
                if st.form_submit_button("Send reset code", type="primary", use_container_width=True):
                    if not req_email.strip():
                        st.error("Enter your email address.")
                    else:
                        created = create_password_reset_code(req_email)
                        if created is not None:
                            target_user, code = created
                            ok, err_msg = send_password_reset_email(
                                to_email=target_user["email"],
                                recipient_name=target_user["name"],
                                code=code,
                            )
                            if not ok:
                                st.error(err_msg)
                            else:
                                st.session_state["popup_reset_email"] = req_email.strip().lower()
                                st.rerun(scope="fragment")
                        else:
                            st.session_state["popup_reset_email"] = req_email.strip().lower()
                            st.rerun(scope="fragment")
        else:
            st.info(
                f"If an account exists for {st.session_state['popup_reset_email']}, "
                "a 6-digit code has been sent. It expires in 15 minutes."
            )
            with st.form("popup_reset_confirm_form"):
                code_in = st.text_input("6-digit reset code", placeholder="123456", key="popup_reset_code")
                new_pw = st.text_input("New password", type="password", placeholder="At least 6 characters", key="popup_new_pw")
                new_pw2 = st.text_input("Confirm new password", type="password", placeholder="Repeat password", key="popup_new_pw2")
                if st.form_submit_button("Reset password", type="primary", use_container_width=True):
                    if new_pw != new_pw2:
                        st.error("Passwords do not match.")
                    else:
                        ok, msg = reset_password_with_code(
                            email=st.session_state["popup_reset_email"],
                            code=code_in,
                            new_password=new_pw,
                        )
                        if ok:
                            st.session_state["popup_reset_email"] = ""
                            st.session_state["login_popup_view"] = "login"
                            st.success(msg)
                            st.rerun(scope="fragment")
                        else:
                            st.error(msg)

    elif view == "signup":
        if st.button("Back", key="popup_signup_back", type="secondary"):
            st.session_state["login_popup_view"] = "choice"
            st.rerun(scope="fragment")

        with st.form("popup_signup_form"):
            name = st.text_input("Full name", placeholder="e.g., Jordan Lee", key="popup_signup_name")
            email = st.text_input("Email", placeholder="you@example.com", key="popup_signup_email")
            pw = st.text_input("Password", type="password", placeholder="At least 6 characters", key="popup_signup_pw")
            pw2 = st.text_input("Confirm password", type="password", placeholder="Repeat password", key="popup_signup_pw2")
            create_btn = st.form_submit_button("Create account", type="primary", use_container_width=True)
            if create_btn:
                if not name.strip() or not email.strip():
                    st.error("Name and email are required.")
                elif len(pw) < 6:
                    st.error("Password must be at least 6 characters.")
                elif pw != pw2:
                    st.error("Passwords do not match.")
                else:
                    try:
                        create_user(name=name, email=email, password=pw, role="user")
                        login_user(email, pw, mode="user")
                        st.session_state["login_popup_view"] = "choice"
                        st.rerun()
                    except ValueError as exc:
                        st.error(str(exc))


def open_login_popup() -> None:
    """Open the login popup, always resetting to the choice screen."""
    st.session_state["login_popup_view"] = "choice"
    _render_login_popup()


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
        st.markdown(
            f"""<style>
.stApp,
html,
body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
header[data-testid="stHeader"] {{
    background: #EAF1F8 !important;
}}
.shine-title {{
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
    animation: wipe 1.8s cubic-bezier(.45, 0, .25, 1) 0.4s forwards,
               glow 2.4s ease-in-out 1.3s;
}}
@keyframes wipe {{ to {{ background-position: 0 0; }} }}
@keyframes glow {{
    0%, 100% {{ filter: drop-shadow(0 0 0 transparent); }}
    40% {{ filter: drop-shadow(0 0 8px rgba(150, 181, 216, 0.7)); }}
}}
</style>
<div class="gate-header">
<div class="shine-title" role="heading" aria-level="1">{page_title}</div>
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
        st.warning(f"Sign in to access {page_label}.")
        st.page_link("pages/0_Login.py", label="Go to login")
        st.stop()
    if user["role"] not in allowed_roles:
        st.error(
            f"Access restricted: {page_label} is only available to "
            f"{' or '.join(r.capitalize() for r in allowed_roles)} accounts. "
            f"You are signed in as {user['role'].capitalize()}."
        )
        st.page_link("pages/0_Login.py", label="Switch account on login page")
        st.stop()
    return user
