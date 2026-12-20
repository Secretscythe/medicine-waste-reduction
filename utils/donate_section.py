"""Reusable clinical v2 Donate a Medicine section (used on Donate page and Home)."""

from __future__ import annotations

import uuid

import streamlit as st

from utils.auth import get_current_user
from utils.db import UPLOADS_DIR, create_medicine
from utils.style import ICON_CAMERA_SVG, ICON_CHECK_SVG, ICON_SHIELD_SVG


def _render_photo_slot(
    slot_id: str,
    title: str,
    helper: str,
) -> object | None:
    """Render a clean single dashed-border upload slot with thumbnail preview + Replace."""
    rev_key = f"{slot_id}_rev"
    if rev_key not in st.session_state:
        st.session_state[rev_key] = 0
    uploader_key = f"{slot_id}_file_{st.session_state[rev_key]}"
    cache_key = f"{slot_id}_cached"

    st.markdown(
        f'<div class="upload-slot-header">'
        f'<span class="upload-slot-icon">{ICON_CAMERA_SVG}</span>'
        f'<div><div class="upload-slot-title">{title}<span class="upload-slot-req">*</span></div>'
        f'<div class="upload-slot-helper">{helper} · PNG, JPG, WEBP</div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    cached = st.session_state.get(cache_key)
    if cached is not None:
        st.markdown(
            f'<div class="upload-preview-badge">{ICON_CHECK_SVG}<span>Photo attached</span></div>',
            unsafe_allow_html=True,
        )
        p_col, b_col = st.columns([1.4, 0.8], gap="small")
        with p_col:
            st.image(cached["bytes"], width=150)
        with b_col:
            st.caption(cached["name"])
            if st.button("Replace", key=f"{slot_id}_replace_{st.session_state[rev_key]}", type="secondary", use_container_width=True):
                st.session_state.pop(cache_key, None)
                st.session_state[rev_key] += 1
                st.rerun()
        return cached

    uploaded = st.file_uploader(
        title,
        type=["png", "jpg", "jpeg", "webp"],
        key=uploader_key,
        label_visibility="collapsed",
    )
    if uploaded is not None:
        st.session_state[cache_key] = {"name": uploaded.name, "bytes": uploaded.getvalue()}
        st.rerun()
    return None


def render_v2_donate_form(key_prefix: str = "donate") -> None:
    """Render the clinical two-card Donate a Medicine section (no logic changes)."""
    user = get_current_user()

    st.markdown(
        '<div style="display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; '
        'gap:10px; margin:1.6rem 0 1rem;">'
        '<div><h1 style="margin:0 0 0.2rem;">Donate a medicine</h1>'
        '<p style="margin:0; color:#526470; font-size:0.95rem;">'
        'Submit sealed, unopened medicine details and pack photos for admin verification.</p></div>'
        '<span class="v2-pill pill-lavender">Status: Pending review</span>'
        '</div>',
        unsafe_allow_html=True,
    )

    left_col, right_col = st.columns([1.05, 1.0], gap="large")

    # LEFT WHITE CARD: Medicine Details + 3-Step Flow + Submit CTA
    with left_col:
        with st.container(border=True):
            st.markdown(
                '<h3 style="margin:0 0 0.9rem; color:#14532D;">Medicine details</h3>',
                unsafe_allow_html=True,
            )

            r1a, r1b = st.columns(2, gap="medium")
            with r1a:
                medicine_name = st.text_input("Medicine name", placeholder="e.g., Amoxicillin", key=f"{key_prefix}_name")
            with r1b:
                strength = st.text_input("Strength", placeholder="e.g., 500 mg", key=f"{key_prefix}_strength")

            r2a, r2b = st.columns(2, gap="medium")
            with r2a:
                quantity = st.number_input("Quantity", min_value=1, max_value=100, value=1, step=1, key=f"{key_prefix}_qty")
            with r2b:
                expiry_date = st.text_input("Expiry date", placeholder="MM / YYYY", key=f"{key_prefix}_exp")

            city_area = st.text_input("City or area", placeholder="e.g., Austin", key=f"{key_prefix}_city")

            # Compact 3-step progress indicator replacing large lavender banner
            st.markdown(
                '<div class="step-flow">'
                '<div class="step-flow-item active"><span class="step-num">1</span><span>Submit</span></div>'
                '<div class="step-sep"></div>'
                '<div class="step-flow-item accent"><span class="step-num">2</span><span>Admin review</span></div>'
                '<div class="step-sep"></div>'
                '<div class="step-flow-item"><span class="step-num">3</span><span>Listing goes live</span></div>'
                '</div>',
                unsafe_allow_html=True,
            )

            submit_clicked = st.button(
                "Send for review",
                type="primary",
                use_container_width=True,
                key=f"{key_prefix}_submit",
            )

            st.markdown(
                f'<div class="trust-microcopy">'
                f'<span style="color:#14532D; display:inline-flex;">{ICON_SHIELD_SVG}</span>'
                f'<span>Only unopened, factory-sealed, in-date medicines are accepted.</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

    # RIGHT MATCHING WHITE CARD: Front & Back Pack Photo Upload Zones
    with right_col:
        with st.container(border=True):
            st.markdown(
                '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.9rem;">'
                '<h3 style="margin:0; color:#14532D;">Pack photos</h3>'
                '<span class="v2-pill pill-lightblue" style="margin:0;">Both required</span>'
                '</div>',
                unsafe_allow_html=True,
            )

            front_photo = _render_photo_slot(
                slot_id=f"{key_prefix}_front",
                title="Front of the pack",
                helper="Show the medicine name and sealed packaging",
            )
            st.markdown('<div style="height:0.65rem;"></div>', unsafe_allow_html=True)
            back_photo = _render_photo_slot(
                slot_id=f"{key_prefix}_back",
                title="Back of the pack",
                helper="Show the expiry date and batch number",
            )

    if submit_clicked:
        if user is None:
            st.warning("Please sign in with a User account to submit your donation.")
            st.page_link("pages/0_Login.py", label="Go to Login →")
            return
        if user["role"] == "admin":
            st.warning("Admin accounts review donations — please switch to a User account to donate.")
            return

        errors = []
        if not medicine_name.strip():
            errors.append("Please enter the medicine name.")
        if not strength.strip():
            errors.append("Please enter the strength (e.g., 500 mg).")
        if not expiry_date.strip():
            errors.append("Please enter the expiry date (e.g., 08 / 2028).")
        if not city_area.strip():
            errors.append("Please enter your city or area.")
        if front_photo is None:
            errors.append("Front of the pack photo is required.")
        if back_photo is None:
            errors.append("Back of the pack photo (expiry date and batch number) is required.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
            f_ext = front_photo["name"].split(".")[-1].lower()
            b_ext = back_photo["name"].split(".")[-1].lower()
            f_path = UPLOADS_DIR / f"don_front_{uuid.uuid4().hex[:10]}.{f_ext}"
            b_path = UPLOADS_DIR / f"don_back_{uuid.uuid4().hex[:10]}.{b_ext}"
            f_path.write_bytes(front_photo["bytes"])
            b_path.write_bytes(back_photo["bytes"])

            med_id = create_medicine(
                donor_id=user["id"],
                medicine_name=medicine_name,
                strength=strength,
                quantity=int(quantity),
                expiry_date=expiry_date,
                city_area=city_area,
                front_photo=str(f_path),
                back_photo=str(b_path),
            )
            # Clear cached upload previews after successful submission
            for slot in (f"{key_prefix}_front", f"{key_prefix}_back"):
                st.session_state.pop(f"{slot}_cached", None)
                st.session_state[f"{slot}_rev"] = st.session_state.get(f"{slot}_rev", 0) + 1
            st.success(
                f"Submitted #{med_id}: **{medicine_name} {strength}** is now **Pending review**. "
                "Track its approval status in My Orders."
            )
