"""Login & User Sign-Up Page — Split-Screen Mockup with User/Admin Toggle."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, login_user, logout_user
from utils.db import create_user, init_db
from utils.style import apply_v2_theme, render_topbar

st.set_page_config(page_title="Log in | Medicine Waste Reduction", page_icon="🔐", layout="wide")
init_db()
apply_v2_theme()

# Split-screen light-blue left panel styling matching Mockup 2
st.markdown(
    '<style>'
    '.login-left-panel { position: relative; overflow: hidden; background: #FFFFFF; '
    'border: 1px solid rgba(0,0,0,0.12); border-radius: 20px; '
    'box-shadow: 0 4px 18px rgba(0,0,0,0.04) !important; '
    'padding: 3.2rem 2.6rem; min-height: 480px; display: flex; flex-direction: column; justify-content: center; }'
    '.login-left-panel::before { content: ""; position: absolute; top: 0; left: 0; right: 0; '
    'height: 4px; background: #346EAA; }'
    '.login-kicker { color: #346EAA; font-size: 0.9rem; font-weight: 700; margin-bottom: 0.85rem; }'
    '.login-hero-title { color: #000000; font-size: 2.25rem; line-height: 1.15; font-weight: 700; '
    'letter-spacing: -0.025em; margin-bottom: 1rem; }'
    '.login-hero-sub { color: #4A4A52; font-size: 0.98rem; line-height: 1.6; margin-bottom: 1.5rem; max-width: 340px; }'
    '</style>',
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

st.markdown("<div style='height:1.2rem;'></div>", unsafe_allow_html=True)
left_col, right_col = st.columns([1.0, 1.15], gap="large")

with left_col:
    st.html(
        """
        <div class="login-left-panel">
            <div class="login-kicker">Medicine Waste Reduction</div>
            <div class="login-hero-title">Don't let unused medicine go to waste.</div>
            <div class="login-hero-sub">
                Donate sealed medicine or buy it. Every pack is checked by an admin first.
            </div>
            <div>
                <span class="v2-pill pill-lavender">Donate</span>
                <span class="v2-pill pill-lavender">Buy</span>
                <span class="v2-pill pill-lavender">Admin verified</span>
            </div>
        </div>
        """
    )

with right_col:
    st.markdown("<div style='height:1.5rem;'></div>", unsafe_allow_html=True)

    login_notice = st.session_state.get("login_notice")
    if login_notice:
        st.info(login_notice)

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
                    st.session_state.pop("login_notice", None)
                    return_page = st.session_state.pop("post_login_page", None)
                    signed = get_current_user()
                    if signed and signed["role"] == "admin":
                        st.switch_page("pages/5_Admin.py")
                    elif signed and signed["role"] == "driver":
                        st.switch_page("pages/6_Driver.py")
                    elif return_page:
                        st.switch_page(return_page)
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
                        st.session_state.pop("login_notice", None)
                        return_page = st.session_state.pop("post_login_page", None)
                        st.switch_page(return_page or "pages/1_Donate.py")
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
