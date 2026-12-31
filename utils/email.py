"""Transactional email helper using the Resend HTTP API."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

import streamlit as st

RESEND_API_URL = "https://api.resend.com/emails"
DEFAULT_FROM_EMAIL = "Medicine Waste Reduction <onboarding@resend.dev>"


def _get_secret(key: str, default: str | None = None) -> str | None:
    try:
        val = st.secrets.get(key)
        if val is not None and str(val).strip():
            return str(val).strip()
    except Exception:
        pass
    env_val = os.environ.get(key)
    if env_val and env_val.strip():
        return env_val.strip()
    return default


def send_password_reset_email(to_email: str, recipient_name: str, code: str) -> tuple[bool, str]:
    """Send a 6-digit password reset code via Resend."""
    api_key = _get_secret("RESEND_API_KEY")
    if not api_key:
        return (
            False,
            "Email sending is not configured yet. Add RESEND_API_KEY to Streamlit secrets.",
        )

    from_email = _get_secret("RESEND_FROM_EMAIL", DEFAULT_FROM_EMAIL) or DEFAULT_FROM_EMAIL
    safe_name = recipient_name.strip() or "there"

    html_body = (
        '<div style="font-family: Inter, -apple-system, Segoe UI, Roboto, sans-serif; '
        'max-width: 480px; margin: 0 auto; color: #000000; line-height: 1.55;">'
        '<h2 style="font-size: 20px; font-weight: 600; margin: 0 0 12px;">Reset your password</h2>'
        f'<p style="margin: 0 0 16px; color: #4A5560;">Hi {safe_name}, use this 6-digit code to reset your '
        'Medicine Waste Reduction password. It expires in 15 minutes.</p>'
        '<div style="background: #EAF1F8; border: 1px solid #96B5D8; border-radius: 8px; '
        'padding: 16px; text-align: center; font-size: 28px; font-weight: 700; '
        f'letter-spacing: 6px; color: #346EAA; margin: 0 0 16px;">{code}</div>'
        '<p style="margin: 0; font-size: 13px; color: #5B6770;">'
        'If you did not request a password reset, you can ignore this email.</p>'
        '</div>'
    )

    text_body = (
        f"Hi {safe_name},\n\n"
        f"Your Medicine Waste Reduction password reset code is: {code}\n"
        "This code expires in 15 minutes.\n\n"
        "If you did not request a password reset, you can ignore this email."
    )

    payload = json.dumps(
        {
            "from": from_email,
            "to": [to_email.strip()],
            "subject": "Your password reset code | Medicine Waste Reduction",
            "html": html_body,
            "text": text_body,
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        RESEND_API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "MedLoop/1.0",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            if 200 <= resp.status < 300:
                return True, "Reset code sent."
            return False, f"Resend returned status {resp.status}."
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            body = json.loads(exc.read().decode("utf-8", errors="ignore"))
            detail = body.get("message") or body.get("name") or ""
        except Exception:
            pass
        msg = f"Could not send email ({exc.code})"
        if detail:
            msg = f"{msg}: {detail}"
        return False, msg
    except Exception as exc:
        return False, f"Could not reach Resend: {exc}"
