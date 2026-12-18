"""Page 1: Donate a Medicine — Exact v2 Mockup with Required Front & Back Photos."""

from __future__ import annotations

import uuid

import streamlit as st

from utils.auth import require_role
from utils.db import UPLOADS_DIR, create_medicine, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(page_title="Donate a Medicine | Medicine Waste Reduction", page_icon="📦", layout="wide")
init_db()
apply_v2_theme()
render_topbar(right_status="Signed in as User")

user = require_role(("user", "driver"), "Donate a medicine")

st.markdown("<div style='height:1.2rem;'></div>", unsafe_allow_html=True)

left_col, right_col = st.columns([1.0, 1.08], gap="large")

with left_col:
    st.markdown("<h1 style='margin-top:0; margin-bottom:1.1rem;'>Donate a medicine</h1>", unsafe_allow_html=True)
    r1a, r1b = st.columns(2, gap="medium")
    with r1a:
        medicine_name = st.text_input("Medicine name", placeholder="Name", key="don_name")
    with r1b:
        strength = st.text_input("Strength", placeholder="500 mg", key="don_strength")

    r2a, r2b = st.columns(2, gap="medium")
    with r2a:
        quantity = st.number_input("Quantity", min_value=1, max_value=100, value=1, step=1, key="don_qty")
    with r2b:
        expiry_date = st.text_input("Expiry date", placeholder="MM / YYYY", key="don_exp")

    city_area = st.text_input("City or area", placeholder="City", key="don_city")

with right_col:
    st.markdown(
        "<div style='font-size:1.05rem; font-weight:700; color:#0F1F17; margin-bottom:0.75rem;'>Photos (both required)</div>",
        unsafe_allow_html=True,
    )
    p1, p2 = st.columns(2, gap="medium")
    with p1:
        st.html(
            """
            <div class="photo-drop-box">
                <div class="cam-icon">📷</div>
                <div style="font-size:0.9rem; font-weight:500;">Front of the pack</div>
            </div>
            """
        )
        front_file = st.file_uploader(
            "Upload front photo",
            type=["png", "jpg", "jpeg", "webp"],
            key="don_front",
            label_visibility="collapsed",
        )
        if front_file is not None:
            st.image(front_file, caption="Front photo ready", use_container_width=True)

    with p2:
        st.html(
            """
            <div class="photo-drop-box">
                <div class="cam-icon">📷</div>
                <div style="font-size:0.9rem; font-weight:500;">Back of the pack (expiry date and batch)</div>
            </div>
            """
        )
        back_file = st.file_uploader(
            "Upload back photo",
            type=["png", "jpg", "jpeg", "webp"],
            key="don_back",
            label_visibility="collapsed",
        )
        if back_file is not None:
            st.image(back_file, caption="Back photo ready", use_container_width=True)

    st.html(
        """
        <div class="lavender-banner">
            After you submit, an admin checks your photos. Your listing goes live only once it is approved.
        </div>
        """
    )

    st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
    act1, act2 = st.columns([1.0, 1.3], gap="medium")
    with act1:
        submit_clicked = st.button("Send for review", type="primary", use_container_width=True)
    with act2:
        st.html(
            '<div style="display:flex; align-items:center; height:46px;">'
            '<span class="v2-pill pill-lightblue">Status: Pending review</span></div>'
        )

    if submit_clicked:
        errors = []
        if not medicine_name.strip():
            errors.append("Please enter the medicine name.")
        if not strength.strip():
            errors.append("Please enter the strength (e.g., 500 mg).")
        if not expiry_date.strip():
            errors.append("Please enter the expiry date (e.g., 08 / 2028).")
        if not city_area.strip():
            errors.append("Please enter your city or area.")
        if front_file is None:
            errors.append("Front photo of the pack is required.")
        if back_file is None:
            errors.append("Back photo showing the expiry date and batch is required.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
            f_ext = front_file.name.split(".")[-1].lower()
            b_ext = back_file.name.split(".")[-1].lower()
            f_path = UPLOADS_DIR / f"don_front_{uuid.uuid4().hex[:10]}.{f_ext}"
            b_path = UPLOADS_DIR / f"don_back_{uuid.uuid4().hex[:10]}.{b_ext}"
            f_path.write_bytes(front_file.getvalue())
            b_path.write_bytes(back_file.getvalue())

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
            st.success(
                f"Submitted #{med_id}: **{medicine_name} {strength}** is now **Pending review**. "
                "Track its approval status in My Orders."
            )

render_disclaimer()
