"""Login & User Sign-Up Page — Split-Screen Layout."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, login_user, logout_user
from utils.db import create_user, init_db
from utils.style import apply_v2_theme, render_topbar

st.set_page_config(
    page_title="Log in | Medicine Waste Reduction",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()

st.markdown(
    """<style>
.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 100% !important;
  width: 100% !important;
  padding: 0 !important;
  margin: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.mwr-topbar-brand) {
  width: 100% !important;
  max-width: 100% !important;
  margin-left: 0 !important;
  margin-right: 0 !important;
}
[data-testid="stMain"] > div > [data-testid="stVerticalBlock"] {
  gap: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) {
  gap: 0 !important;
  align-items: stretch !important;
  min-height: calc(100vh - 76px) !important;
  background: #EAF1F8 !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:first-child {
  padding: 0 !important;
  background: #346EAA !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:last-child {
  background: #EAF1F8 !important;
  padding: 48px 40px !important;
  justify-content: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:last-child > [data-testid="stVerticalBlock"] {
  max-width: 460px;
  width: 100%;
  margin: 0 auto;
  gap: 16px !important;
}
.login-left-panel {
  background: #346EAA;
  min-height: calc(100vh - 76px);
  height: 100%;
  padding: 56px 56px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.login-left-inner {
  max-width: 460px;
  margin: 0 auto;
}
.login-quote {
  color: #FFFFFF !important;
  font-size: clamp(2rem, 3.2vw, 2.75rem) !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  letter-spacing: -0.015em !important;
  margin: 0 0 16px !important;
}
.login-sub {
  color: rgba(255, 255, 255, 0.88) !important;
  font-size: 16px !important;
  font-weight: 400 !important;
  line-height: 1.55 !important;
  margin: 0 !important;
}
/* Centered white auth card */
.st-key-auth_card {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 12px !important;
  padding: 32px !important;
  box-shadow: none !important;
  box-sizing: border-box !important;
}
.st-key-auth_card [data-testid="stForm"] {
  border: none !important;
  padding: 0 !important;
  background: transparent !important;
}
.st-key-auth_card [data-testid="stForm"] [data-testid="stVerticalBlock"] {
  gap: 16px !important;
}
.st-key-auth_card .auth-card-title {
  font-size: 22px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  line-height: 1.3 !important;
  margin: 0 0 4px !important;
}
.st-key-auth_card .auth-card-sub {
  font-size: 14px !important;
  font-weight: 400 !important;
  color: #5B6770 !important;
  line-height: 1.5 !important;
  margin: 0 0 16px !important;
}
/* Smaller field labels */
.st-key-auth_card .stTextInput label {
  margin-bottom: 6px !important;
}
.st-key-auth_card .stTextInput label p {
  font-size: 13px !important;
  font-weight: 500 !important;
  color: #2B333B !important;
  line-height: 1.35 !important;
}
/* 8px rounded inputs & buttons */
.st-key-auth_card .stTextInput [data-baseweb="input"] {
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  min-height: 44px !important;
  background: #FFFFFF !important;
}
.st-key-auth_card .stTextInput input {
  border-radius: 8px !important;
  font-size: 14px !important;
  padding: 10px 14px !important;
}
.st-key-auth_card .stFormSubmitButton {
  margin-top: 8px !important;
}
.st-key-auth_card button[data-testid="stBaseButton-primary"],
.st-key-auth_card button[data-testid="baseButton-primary"],
.st-key-auth_card .stButton > button[kind="primary"],
.st-key-auth_card .stFormSubmitButton > button {
  border-radius: 8px !important;
  min-height: 44px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
.st-key-auth_card button[data-testid="stBaseButton-secondary"],
.st-key-auth_card button[data-testid="baseButton-secondary"],
.st-key-auth_card .stButton > button[kind="secondary"] {
  border-radius: 8px !important;
  min-height: 42px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
/* Text link style for "Already have an account? Sign in" */
.st-key-auth_card .st-key-go_to_signin_link {
  display: flex;
  justify-content: center;
  margin-top: 8px !important;
}
.st-key-auth_card .st-key-go_to_signin_link button,
.st-key-auth_card .st-key-go_to_signin_link button[data-testid="stBaseButton-tertiary"],
.st-key-auth_card .st-key-go_to_signin_link button[data-testid="stBaseButton-secondary"],
.st-key-auth_card .st-key-go_to_signin_link button:hover,
.st-key-auth_card .st-key-go_to_signin_link button:focus {
  background: transparent !important;
  border: none !important;
  padding: 4px 0 !important;
  min-height: auto !important;
  height: auto !important;
  width: auto !important;
  color: #346EAA !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  box-shadow: none !important;
}
.st-key-auth_card .st-key-go_to_signin_link button * {
  color: #346EAA !important;
  font-size: 14px !important;
  font-weight: 500 !important;
}
.st-key-auth_card .st-key-go_to_signin_link button:hover * {
  text-decoration: underline !important;
  color: #000000 !important;
}
/* Expander below the card */
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) [data-testid="stExpander"] {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
}
@media (max-width: 780px) {
  .login-left-panel {
    min-height: auto;
    height: auto;
    padding: 36px 24px;
  }
  div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:last-child {
    padding: 24px 16px 40px !important;
  }
  .st-key-auth_card {
    padding: 24px !important;
  }
}
</style>""",
    unsafe_allow_html=True,
)

render_topbar()

user = get_current_user()
if user is not None:
    st.markdown(f"### You are signed in as **{user['name']}** (`{user['role']}`)")
    c1, c2, c3 = st.columns([1.2, 1.2, 3])
    if user["role"] in ("admin", "master_admin"):
        c1.page_link("pages/5_Admin.py", label="Open Admin Review Queue →")
    elif user["role"] == "driver":
        c1.page_link("pages/6_Driver.py", label="Open Driver Pickup Check →")
    else:
        c1.page_link("pages/1_Donate.py", label="Go to Donate a Medicine →")
    if c2.button("Sign out", type="secondary"):
        logout_user()
        st.rerun()
    st.stop()

if "login_mode" not in st.session_state:
    st.session_state["login_mode"] = "user"
if "show_signup" not in st.session_state:
    st.session_state["show_signup"] = st.query_params.get("signup") == "1"
elif st.query_params.get("signup") == "1":
    st.session_state["show_signup"] = True
    st.query_params.clear()

left_col, right_col = st.columns([1.0, 1.0], gap="small")

with left_col:
    st.html(
        """
        <div class="login-left-panel">
            <div class="login-left-inner">
                <div class="login-quote">Don't let unused medicine go to waste.</div>
                <p class="login-sub">One account lets you donate and buy approved medicine.</p>
            </div>
        </div>
        """
    )

with right_col:
    with st.container(key="auth_card"):
        if not st.session_state["show_signup"]:
            t1, t2 = st.columns(2, gap="small")
            is_user = st.session_state["login_mode"] == "user"
            with t1:
                if st.button("User login", type="primary" if is_user else "secondary", use_container_width=True):
                    st.session_state["login_mode"] = "user"
                    st.rerun()
            with t2:
                if st.button("Admin login", type="primary" if not is_user else "secondary", use_container_width=True):
                    st.session_state["login_mode"] = "admin"
                    st.rerun()

            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            with st.form("login_form"):
                email = st.text_input("Email", placeholder="you@example.com")
                password = st.text_input("Password", type="password", placeholder="Password")
                submitted = st.form_submit_button("Sign in", type="primary", use_container_width=True)
                if submitted:
                    ok, msg = login_user(email, password, mode=st.session_state["login_mode"])
                    if ok:
                        st.success(msg)
                        signed = get_current_user()
                        if signed and signed["role"] in ("admin", "master_admin"):
                            st.switch_page("pages/5_Admin.py")
                        elif signed and signed["role"] == "driver":
                            st.switch_page("pages/6_Driver.py")
                        else:
                            st.switch_page("pages/1_Donate.py")
                    else:
                        st.error(msg)

            if st.button("New here? Create a user account", type="secondary", use_container_width=True):
                st.session_state["show_signup"] = True
                st.rerun()
            st.markdown(
                "<p style='text-align:center; color:#5B6770; font-size:13px; margin:8px 0 0;'>"
                "Admin accounts are created by staff.</p>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="auth-card-title">Create a user account</div>'
                '<p class="auth-card-sub">One User account covers both donating and buying approved medicine.</p>',
                unsafe_allow_html=True,
            )
            with st.form("signup_form"):
                name = st.text_input("Full name", placeholder="e.g., Jordan Lee")
                email = st.text_input("Email", placeholder="you@example.com")
                pw = st.text_input("Password", type="password", placeholder="At least 6 characters")
                pw2 = st.text_input("Confirm password", type="password", placeholder="Repeat password")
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
                            st.session_state["show_signup"] = False
                            st.switch_page("pages/1_Donate.py")
                        except ValueError as exc:
                            st.error(str(exc))

            if st.button("Already have an account? Sign in", key="go_to_signin_link", type="tertiary"):
                st.session_state["show_signup"] = False
                st.rerun()

    with st.expander("Prototype demo accounts"):
        st.markdown(
            """
            - **User (Donor / Buyer):** `user@medloop.org` / `user123` *(use User login)*
            - **Driver:** `driver@medloop.org` / `driver123` *(use User login)*
            - **Admin:** `admin@medloop.org` / `admin123` *(use Admin login)*
            """
        )
