"""Page 1: Donate a Medicine — NGLORA 'Apothecary's Formulary' Style."""

from __future__ import annotations

import uuid

import streamlit as st

from utils.auth import get_current_user, render_signed_out_gate, require_role
from utils.db import UPLOADS_DIR, create_medicine, init_db
from utils.style import (
    ICON_CAMERA_SVG,
    ICON_CHECK_SVG,
    apply_v2_theme,
    render_disclaimer,
    render_topbar,
)

st.set_page_config(
    page_title="Donate a Medicine | Medicine Waste Reduction",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()
render_topbar(right_status="Signed in as User")

play_donate_intro = not st.session_state.get("donate_intro_played", False)
st.session_state["donate_intro_played"] = True

if get_current_user() is None:
    render_signed_out_gate(
        page_title="Donate a medicine",
        subtitle="Give sealed, in-date medicine a second use. An admin checks every pack before it is listed.",
        steps_heading="How donating works",
        steps=[
            ("Check your pack", "It must be sealed, unopened and in its original packaging."),
            ("Add the details and two photos", "Name, strength, quantity, expiry date, city, and a front and back photo."),
            ("An admin reviews it", "Approved packs appear for buyers. You see the status in My Orders."),
        ],
        cta_heading="Sign in to donate",
        cta_body="You need an account to submit a donation and follow its status.",
        cta_note="Takes about two minutes.",
        checklist_heading="What you'll need",
        checklist_items=[
            "A sealed, unopened medicine in original packaging",
            "A visible expiry date and batch number on the back",
            "A clear front photo and back photo",
        ],
        accept_text="Unopened, factory-sealed, in-date medicine in original packaging",
        reject_text="Opened, damaged or expired packs, and controlled or refrigerated medicines",
        show_disclaimer=True,
        stop=True,
        key_prefix="donate",
        shine_title=True,
        play_intro=play_donate_intro,
    )

user = require_role(("user", "driver"), "Donate a medicine")


def _render_photo_slot(slot_id: str, title: str, helper: str) -> dict | None:
    """Render a flat 0px-radius dashed upload slot with preview + Replace."""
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


# Center-aligned headline & subtitle (first visit plays shine -> full-page blue; subsequent visits stay blue)
if play_donate_intro:
    _sid = uuid.uuid4().hex[:8]
    st.markdown(
        f"""<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{
    background-color: #EAEAEE !important;
    animation: donatePageBlue_{_sid} 0.9s ease 1.6s forwards !important;
}}
.shine-title-{_sid} {{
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
    margin: 0 auto 14px;
    animation: wipe_{_sid} 1.8s cubic-bezier(.45, 0, .25, 1) 0.4s forwards,
               glow_{_sid} 2.4s ease-in-out 1.3s,
               donateTitleWhite_{_sid} 0.6s ease 1.85s forwards;
}}
.formulary-subtitle {{
    animation: donateSubLight_{_sid} 0.9s ease 1.6s forwards !important;
}}
.formulary-tag {{
    animation: donateTagLight_{_sid} 0.9s ease 1.6s forwards !important;
}}
.disclaimer-bar {{
    animation: donateDiscLight_{_sid} 0.9s ease 1.6s forwards !important;
}}
.disclaimer-bar strong {{
    animation: donateStrongLight_{_sid} 0.9s ease 1.6s forwards !important;
}}
.st-key-donate_form_card,
.st-key-donate_photos_card {{
    border-radius: 8px !important;
    animation: donateCardBorder_{_sid} 0.9s ease 1.6s forwards !important;
}}
@keyframes wipe_{_sid} {{
    to {{ background-position: 0 0; }}
}}
@keyframes glow_{_sid} {{
    0%, 100% {{ filter: drop-shadow(0 0 0 transparent); }}
    40% {{ filter: drop-shadow(0 0 10px rgba(150, 181, 216, 0.85)); }}
}}
@keyframes donatePageBlue_{_sid} {{
    from {{ background-color: #EAEAEE; }}
    to {{ background-color: #346EAA; }}
}}
@keyframes donateTitleWhite_{_sid} {{
    from {{ color: transparent; -webkit-text-fill-color: transparent; }}
    to {{ color: #FFFFFF; -webkit-text-fill-color: #FFFFFF; }}
}}
@keyframes donateSubLight_{_sid} {{
    from {{ color: #4A4A52; }}
    to {{ color: rgba(255, 255, 255, 0.88); }}
}}
@keyframes donateTagLight_{_sid} {{
    from {{ background: rgba(150, 181, 216, 0.25); border-color: #96B5D8; color: #000000; }}
    to {{ background: rgba(255, 255, 255, 0.16); border-color: rgba(255, 255, 255, 0.45); color: #FFFFFF; }}
}}
@keyframes donateDiscLight_{_sid} {{
    from {{ color: #4A4A52; border-top-color: rgba(0, 0, 0, 0.16); }}
    to {{ color: rgba(255, 255, 255, 0.82); border-top-color: rgba(255, 255, 255, 0.28); }}
}}
@keyframes donateStrongLight_{_sid} {{
    from {{ color: #000000; }}
    to {{ color: #FFFFFF; }}
}}
@keyframes donateCardBorder_{_sid} {{
    from {{ border-color: rgba(0, 0, 0, 0.16); }}
    to {{ border-color: rgba(255, 255, 255, 0.35); }}
}}
</style>
<div class="formulary-hero" style="max-width:780px;">
<div class="shine-title-{_sid}" role="heading" aria-level="1">Donate a medicine</div>
<p class="formulary-subtitle">
Thank you for helping medicine reach someone who needs it. Add the details and two photos, and an admin will check them.
</p>
<span class="formulary-tag">Status: Pending review</span>
</div>""",
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #346EAA !important;
}
.shine-title-static {
    width: fit-content;
    font-size: 42px;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.025em;
    color: #FFFFFF !important;
    margin: 0 auto 14px;
}
.formulary-subtitle {
    color: rgba(255, 255, 255, 0.88) !important;
}
.formulary-tag {
    background: rgba(255, 255, 255, 0.16) !important;
    border-color: rgba(255, 255, 255, 0.45) !important;
    color: #FFFFFF !important;
}
.disclaimer-bar {
    color: rgba(255, 255, 255, 0.82) !important;
    border-top-color: rgba(255, 255, 255, 0.28) !important;
}
.disclaimer-bar strong {
    color: #FFFFFF !important;
}
.st-key-donate_form_card,
.st-key-donate_photos_card {
    border-radius: 8px !important;
    border-color: rgba(255, 255, 255, 0.35) !important;
}
</style>
<div class="formulary-hero" style="max-width:780px;">
<div class="shine-title-static" role="heading" aria-level="1">Donate a medicine</div>
<p class="formulary-subtitle">
Thank you for helping medicine reach someone who needs it. Add the details and two photos, and an admin will check them.
</p>
<span class="formulary-tag">Status: Pending review</span>
</div>""",
        unsafe_allow_html=True,
    )

# Symmetrical two equal columns on desktop, stacked on mobile
left_col, right_col = st.columns(2, gap="large")

with left_col:
    with st.container(border=True, key="donate_form_card"):
        st.markdown(
            '<h3 style="margin:0 0 16px;">Medicine details</h3>',
            unsafe_allow_html=True,
        )

        r1a, r1b = st.columns(2, gap="medium")
        with r1a:
            medicine_name = st.text_input("Medicine name", placeholder="e.g., Amoxicillin", key="page_don_name")
        with r1b:
            strength = st.text_input("Strength", placeholder="e.g., 500 mg", key="page_don_strength")

        r2a, r2b = st.columns(2, gap="medium")
        with r2a:
            quantity = st.number_input("Quantity", min_value=1, max_value=100, value=1, step=1, key="page_don_qty")
        with r2b:
            expiry_date = st.text_input("Expiry date", placeholder="MM / YYYY", key="page_don_exp")

        city_area = st.text_input("City or area", placeholder="e.g., Austin", key="page_don_city")

        # Square numbered progress steps with thin 1px connecting lines
        st.markdown(
            '<div class="step-flow">'
            '<div class="step-flow-item step-current"><span class="step-sq">1</span><span>Submit</span></div>'
            '<div class="step-sep"></div>'
            '<div class="step-flow-item"><span class="step-sq">2</span><span>Admin review</span></div>'
            '<div class="step-sep"></div>'
            '<div class="step-flow-item"><span class="step-sq">3</span><span>Listing goes live</span></div>'
            '</div>',
            unsafe_allow_html=True,
        )

        submit_clicked = st.button(
            "Send for review",
            type="primary",
            use_container_width=True,
            key="page_don_submit",
        )

        st.markdown(
            '<div class="trust-microcopy">'
            'Only unopened, factory-sealed, in-date medicines are accepted.'
            '</div>',
            unsafe_allow_html=True,
        )

with right_col:
    with st.container(border=True, key="donate_photos_card"):
        st.markdown(
            '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">'
            '<h3 style="margin:0;">Pack photos</h3>'
            '<span class="formulary-tag">Both required</span>'
            '</div>',
            unsafe_allow_html=True,
        )

        front_photo = _render_photo_slot(
            slot_id="page_don_front",
            title="Front of the pack",
            helper="Show the medicine name and sealed packaging",
        )
        st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)
        back_photo = _render_photo_slot(
            slot_id="page_don_back",
            title="Back of the pack",
            helper="Show the expiry date and batch number",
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
        for slot in ("page_don_front", "page_don_back"):
            st.session_state.pop(f"{slot}_cached", None)
            st.session_state[f"{slot}_rev"] = st.session_state.get(f"{slot}_rev", 0) + 1
        st.success(
            f"Submitted #{med_id}: **{medicine_name} {strength}** is now **Pending review**. "
            "Track its approval status in My Orders."
        )

render_disclaimer()
