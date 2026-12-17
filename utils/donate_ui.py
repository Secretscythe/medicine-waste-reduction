"""Reusable Donate a Medicine UI section (used on Home below Live Impact and on Donate page)."""

from __future__ import annotations

import uuid
from datetime import date, timedelta

import streamlit as st

from utils.db import (
    MEDICINE_CATEGORIES,
    PACKAGING_CONDITIONS,
    UPLOADS_DIR,
    create_donation,
)
from utils.expiry import get_expiry_info
from utils.ui import expiry_pill_html


def render_donate_section(key_prefix: str = "donate") -> None:
    """Render the full Donate a Medicine form and eligibility guide."""
    st.markdown(
        "<h2 style='color:#14532D; margin-top:2rem; margin-bottom:0.35rem;'>Donate a Medicine</h2>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "Register unused, **unopened and factory-sealed** medicines so verified charities can request and distribute them safely."
    )

    col_form, col_guide = st.columns([1.45, 0.85], gap="large")

    with col_guide:
        st.html(
            """
            <div class="med-card med-card-accent">
                <h3 style="margin-top:0; color:#14532D;">Eligibility Checklist</h3>
                <ul style="padding-left:1.15rem; line-height:1.75; font-size:0.93rem; color:#3B4650;">
                    <li><strong>Sealed &amp; unopened:</strong> Original box, bottle, or blister pack with intact safety seal.</li>
                    <li><strong>In-date:</strong> Expiry date must be in the future (ideally 3+ months left).</li>
                    <li><strong>Room-temperature only:</strong> No refrigerated or cold-chain items.</li>
                    <li><strong>No controlled substances:</strong> Excluded for safety and legal compliance.</li>
                </ul>
            </div>
            <div class="med-card">
                <h4 style="margin-top:0; color:#4A3D8F;">Expiry Band Guide</h4>
                <p style="margin-bottom:0.5rem;"><span class="pill pill-green">Green</span> More than 6 months left</p>
                <p style="margin-bottom:0.5rem;"><span class="pill pill-amber">Amber</span> 3 to 6 months left</p>
                <p style="margin-bottom:0.5rem;"><span class="pill pill-red">Red</span> Under 3 months left (urgent)</p>
                <p style="margin-bottom:0;"><span class="pill pill-gray">Blocked</span> Expired items cannot be listed</p>
            </div>
            """
        )

    with col_form:
        st.subheader("1. Check Expiration Date First")
        selected_expiry = st.date_input(
            "Medicine expiry date",
            value=date.today() + timedelta(days=240),
            help="Expired medicines are automatically blocked.",
            key=f"{key_prefix}_expiry_date",
        )
        exp_info = get_expiry_info(selected_expiry)
        if exp_info.is_expired:
            st.error(
                f"This medicine is expired ({exp_info.days_left} days remaining) and cannot be donated. "
                "Please dispose of it safely at a local pharmacy take-back box."
            )
        else:
            st.html(
                f'<div style="margin-bottom:0.75rem;">Shelf-life status: {expiry_pill_html(exp_info.band, exp_info.label)}</div>'
            )

        st.subheader("2. Medicine & Donor Details")
        with st.form(f"{key_prefix}_medicine_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                medicine_name = st.text_input("Medicine name *", placeholder="e.g., Ibuprofen")
                strength = st.text_input("Strength / dosage *", placeholder="e.g., 200 mg or 60 count")
                quantity = st.number_input("Quantity (boxes / bottles) *", min_value=1, max_value=200, value=1, step=1)
            with c2:
                category = st.selectbox("Type of medicine *", MEDICINE_CATEGORIES)
                packaging_condition = st.selectbox("Packaging condition *", PACKAGING_CONDITIONS)
                city = st.text_input("City / Area *", placeholder="e.g., Austin")

            st.markdown("---")
            d1, d2 = st.columns(2)
            with d1:
                donor_name = st.text_input("Your name *", placeholder="e.g., Jordan Lee")
            with d2:
                donor_contact = st.text_input(
                    "Contact (email or phone) *",
                    placeholder="Private — never shown publicly",
                    help="Stored privately for coordination and admin verification only.",
                )

            photo_file = st.file_uploader(
                "Photo of unopened packaging & expiry label (optional)",
                type=["png", "jpg", "jpeg", "webp"],
            )

            st.markdown("**Safety Confirmation**")
            chk_sealed = st.checkbox("I confirm this medicine is unopened, factory-sealed, and in its original packaging.")
            chk_safe = st.checkbox("I confirm this is NOT a controlled substance, refrigerated item, or tampered product.")

            submitted = st.form_submit_button("Register Medicine Donation", type="primary", use_container_width=True)

            if submitted:
                errors = []
                if exp_info.is_expired:
                    errors.append("Expired medicines are blocked from donation.")
                if not medicine_name.strip():
                    errors.append("Medicine name is required.")
                if not strength.strip():
                    errors.append("Strength / dosage is required.")
                if not city.strip():
                    errors.append("City / Area is required.")
                if not donor_name.strip():
                    errors.append("Your name is required.")
                if not donor_contact.strip():
                    errors.append("Contact information is required (kept private).")
                if not (chk_sealed and chk_safe):
                    errors.append("Please check both safety confirmation boxes before submitting.")

                if errors:
                    for err in errors:
                        st.error(err)
                else:
                    saved_photo_path = None
                    if photo_file is not None:
                        UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
                        ext = photo_file.name.split(".")[-1].lower()
                        fname = f"med_{uuid.uuid4().hex[:10]}.{ext}"
                        out_path = UPLOADS_DIR / fname
                        out_path.write_bytes(photo_file.getvalue())
                        saved_photo_path = str(out_path)

                    donation_id = create_donation(
                        donor_name=donor_name,
                        donor_contact=donor_contact,
                        medicine_name=medicine_name,
                        category=category,
                        strength=strength,
                        quantity=int(quantity),
                        expiry_date=selected_expiry,
                        packaging_condition=packaging_condition,
                        city=city,
                        photo_path=saved_photo_path,
                    )
                    st.success(
                        f"Donation #{donation_id} registered! **{medicine_name} ({strength})** is now listed "
                        f"for verified NGOs in **{city}**. Your contact details remain private."
                    )
                    st.balloons()
