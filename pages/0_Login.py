"""Login & User Sign-Up Page — Split-Screen Mockup with User/Admin Toggle."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, login_user, logout_user
from utils.db import create_user, init_db
from utils.style import apply_v2_theme, render_topbar

st.set_page_config(
    page_title="Log in | Medicine Waste Reduction",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()

# Full-bleed split-screen left panel with endless Impact marquee
st.markdown(
    """<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&display=swap');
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
[data-testid="stMain"] [data-testid="stVerticalBlock"] {
  gap: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) {
  gap: 0 !important;
  align-items: stretch !important;
  min-height: calc(100vh - 76px) !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:first-child {
  padding: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:last-child {
  padding: 3.5rem 4.5rem !important;
  justify-content: center !important;
}
div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:last-child > [data-testid="stVerticalBlock"] {
  max-width: 480px;
  width: 100%;
  margin: 0 auto;
  gap: 0.75rem !important;
}
.login-left-panel {
  position: relative;
  overflow: hidden;
  background: #FFFFFF;
  border: none;
  border-right: 1px solid rgba(0, 0, 0, 0.12);
  border-radius: 0;
  box-shadow: none !important;
  height: calc(100vh - 76px);
  min-height: 620px;
  padding: 0 3.5rem;
  box-sizing: border-box;
}
.login-marquee-viewport {
  height: 100%;
  overflow: hidden;
  -webkit-mask-image: linear-gradient(to bottom, transparent 0%, #000 10%, #000 90%, transparent 100%);
  mask-image: linear-gradient(to bottom, transparent 0%, #000 10%, #000 90%, transparent 100%);
}
.login-marquee-track {
  display: flex;
  flex-direction: column;
  animation: loginMarqueeUp 22s linear infinite;
}
.login-left-panel .login-marquee-item {
  font-family: Impact, "Haettenschweiler", "Arial Narrow Bold", "Anton", sans-serif !important;
  font-size: clamp(2.8rem, 4.2vw, 4.2rem) !important;
  font-weight: 400 !important;
  line-height: 1.08 !important;
  letter-spacing: 0.01em !important;
  color: #000000 !important;
  padding: 1.75rem 0;
  border-bottom: 1px solid rgba(0, 0, 0, 0.08);
}
@keyframes loginMarqueeUp {
  0% { transform: translateY(0); }
  100% { transform: translateY(-50%); }
}
@media (max-width: 780px) {
  .login-left-panel {
    height: 320px;
    min-height: 320px;
    padding: 0 1.5rem;
    border-right: none;
    border-bottom: 1px solid rgba(0, 0, 0, 0.12);
  }
  div[data-testid="stHorizontalBlock"]:has(.login-left-panel) > div[data-testid="stColumn"]:last-child {
    padding: 2rem 1.25rem !important;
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
    if user["role"] == "admin":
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
    marquee_items = "".join(
        '<div class="login-marquee-item">&ldquo;Don\'t let unused medicine go to waste.&rdquo;</div>'
        for _ in range(8)
    )
    st.html(
        f"""
        <div class="login-left-panel">
            <div class="login-marquee-viewport">
                <div class="login-marquee-track">
                    {marquee_items}
                </div>
            </div>
        </div>
        """
    )

with right_col:

    if not st.session_state["show_signup"]:
        # Segmented User login / Admin login toggle matching Mockup 2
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

        st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password", placeholder="Password")
            submitted = st.form_submit_button("Sign in", type="primary", use_container_width=True)
            if submitted:
                ok, msg = login_user(email, password, mode=st.session_state["login_mode"])
                if ok:
                    st.success(msg)
                    signed = get_current_user()
                    if signed and signed["role"] == "admin":
                        st.switch_page("pages/5_Admin.py")
                    elif signed and signed["role"] == "driver":
                        st.switch_page("pages/6_Driver.py")
                    else:
                        st.switch_page("pages/1_Donate.py")
                else:
                    st.error(msg)

        # Sign-up link for users only
        s1, s2, s3 = st.columns([1, 2, 1])
        with s2:
            if st.button("New here? Create a user account", type="secondary", use_container_width=True):
                st.session_state["show_signup"] = True
                st.rerun()
        st.markdown(
            "<p style='text-align:center; color:#4A6357; font-size:0.86rem; margin-top:0.5rem;'>"
            "Admin accounts are created by staff.</p>",
            unsafe_allow_html=True,
        )
    else:
        st.subheader("Create a user account")
        st.caption("One User account covers both donating and buying approved medicine.")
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

        if st.button("← Back to Sign in", type="secondary"):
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
