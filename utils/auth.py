"""Session-based authentication & role-based access control (User, Driver, Admin)."""

from __future__ import annotations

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


def require_role(allowed_roles: tuple[str, ...], page_label: str) -> dict[str, Any]:
    """Block page access unless the signed-in user holds one of allowed_roles."""
    user = get_current_user()
    if user is None:
        st.warning(f"Please sign in to access **{page_label}**.")
        st.page_link("pages/0_Login.py", label="Go to Login →", icon="🔐")
        st.stop()
    if user["role"] not in allowed_roles:
        st.error(
            f"Access restricted: **{page_label}** is only available to "
            f"{' or '.join(r.capitalize() for r in allowed_roles)} accounts. "
            f"You are currently signed in as **{user['role'].capitalize()}**."
        )
        st.page_link("pages/0_Login.py", label="Switch account on Login page →", icon="🔐")
        st.stop()
    return user
