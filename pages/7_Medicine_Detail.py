"""Page 7: Medicine Detail — Data & Contact/Buy on Left, Photos on Right."""

from __future__ import annotations

import html
import json
from pathlib import Path

import streamlit as st

from utils.auth import get_current_user, open_login_popup
from utils.db import (
    create_order,
    create_seller_message,
    get_medicine_by_id,
    get_seller_messages_for_listing,
    init_db,
)
from utils.style import ICON_CAMERA_SVG, apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(
    page_title="Medicine details | Medicine Waste Reduction",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()
render_topbar()

st.markdown(
    """<style>
.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 1120px !important;
  padding-top: 0 !important;
  padding-bottom: 56px !important;
  padding-left: 40px !important;
  padding-right: 40px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  box-sizing: border-box !important;
}
.st-key-med_back_btn {
  margin-top: 28px !important;
  margin-bottom: 16px !important;
}
.st-key-med_back_btn button,
.st-key-med_back_btn button[data-testid="stBaseButton-tertiary"],
.st-key-med_back_btn button[data-testid="stBaseButton-secondary"],
.st-key-med_back_btn button:hover,
.st-key-med_back_btn button:focus {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
  min-height: auto !important;
  height: auto !important;
  width: auto !important;
  color: #346EAA !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  box-shadow: none !important;
}
.st-key-med_back_btn button * {
  color: #346EAA !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  margin: 0 !important;
  padding: 0 !important;
}
.st-key-med_back_btn button:hover * {
  text-decoration: underline !important;
  color: #000000 !important;
}
.st-key-med_data_panel,
.st-key-med_actions_panel,
.st-key-med_photos_panel {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 24px !important;
  box-shadow: none !important;
  margin-bottom: 20px !important;
}
.med-detail-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 20px;
}
.med-detail-title-row {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
}
.med-detail-title {
  font-size: 28px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  letter-spacing: -0.01em !important;
  color: #000000 !important;
  margin: 0 !important;
}
.med-detail-strength {
  font-size: 13px !important;
  font-weight: 600 !important;
  color: #2B333B !important;
  background: #F3F4F7;
  border: 1px solid #D5D7DD;
  padding: 3px 10px;
  border-radius: 6px;
}
.med-spec-list {
  display: flex;
  flex-direction: column;
  border-top: 1px solid #E3E5EA;
}
.med-spec-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 12px 0;
  border-bottom: 1px solid #E3E5EA;
  font-size: 14px;
}
.med-spec-row:last-child {
  border-bottom: none;
}
.med-spec-label {
  color: #5B6770;
  font-weight: 500;
}
.med-spec-val {
  color: #000000;
  font-weight: 600;
  text-align: right;
  font-variant-numeric: tabular-nums;
}
.med-panel-heading {
  font-size: 18px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  line-height: 1.35 !important;
  margin: 0 0 12px !important;
}
.med-sub-note {
  font-size: 14px !important;
  color: #4A5560 !important;
  line-height: 1.5 !important;
  margin: 0 0 16px !important;
}
.med-divider {
  border-top: 1px solid #E3E5EA;
  margin: 20px 0;
}
.med-msg-item {
  background: #F3F4F7;
  border: 1px solid #E3E5EA;
  border-radius: 8px;
  padding: 10px 14px;
  margin-bottom: 10px;
}
.med-msg-meta {
  font-size: 12px;
  color: #5B6770;
  margin-bottom: 4px;
}
.med-msg-body {
  font-size: 14px;
  color: #000000;
  line-height: 1.45;
}
.st-key-med_actions_panel button[data-testid="stBaseButton-primary"],
.st-key-med_actions_panel button[data-testid="baseButton-primary"],
.st-key-med_actions_panel .stButton > button[kind="primary"] {
  border-radius: 8px !important;
  min-height: 44px !important;
  font-size: 15px !important;
  font-weight: 600 !important;
}
.st-key-med_actions_panel button[data-testid="stBaseButton-secondary"],
.st-key-med_actions_panel button[data-testid="baseButton-secondary"],
.st-key-med_actions_panel .stButton > button[kind="secondary"],
.st-key-med_actions_panel .stFormSubmitButton > button {
  border-radius: 8px !important;
  min-height: 42px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
.st-key-med_actions_panel [data-testid="stForm"] {
  border: none !important;
  padding: 0 !important;
  background: transparent !important;
}
.st-key-med_actions_panel .stTextArea [data-baseweb="textarea"] {
  border-radius: 8px !important;
  border: 1px solid #D5D7DD !important;
}
.med-photo-caption {
  font-size: 13px;
  font-weight: 500;
  color: #4A5560;
  margin: 0 0 8px;
}
.med-photo-wrap {
  margin-bottom: 20px;
}
@media (max-width: 768px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-left: 16px !important;
    padding-right: 16px !important;
  }
}
</style>""",
    unsafe_allow_html=True,
)

if st.button("Back to Buy medicine", key="med_back_btn", type="tertiary"):
    st.switch_page("pages/2_Buy.py")

raw_id = st.session_state.get("selected_medicine_id") or st.query_params.get("id")
med_id: int | None = None
if raw_id is not None:
    try:
        med_id = int(str(raw_id))
    except ValueError:
        med_id = None

if med_id is None:
    st.info("Select a medicine from the Buy page to view its details and photos.")
    st.page_link("pages/2_Buy.py", label="Go to Buy medicine")
    render_disclaimer()
    st.stop()

med = get_medicine_by_id(med_id)
if med is None:
    st.error("Medicine listing not found.")
    st.page_link("pages/2_Buy.py", label="Go to Buy medicine")
    render_disclaimer()
    st.stop()

user = get_current_user()

left_col, right_col = st.columns([1.05, 1.15], gap="large")

with left_col:
    # 1. Medicine data
    with st.container(key="med_data_panel"):
        med_name = html.escape(str(med["medicine_name"]))
        med_strength = html.escape(str(med["strength"]))
        med_qty = int(med["quantity"])
        med_exp = html.escape(str(med["expiry_date"]))
        med_city = html.escape(str(med["city_area"]))
        med_seller = html.escape(str(med.get("contact_name") or med["donor_name"]))
        med_date = html.escape(str(med["created_at"])[:10])
        med_status = str(med["status"])

        st.markdown(
            f'<div class="med-detail-header">'
            f'<div class="med-detail-title-row">'
            f'<div class="med-detail-title">{med_name}</div>'
            f'<span class="med-detail-strength">{med_strength}</span>'
            f'</div>'
            f'{status_pill(med_status)}'
            f'</div>'
            f'<div class="med-spec-list">'
            f'<div class="med-spec-row"><span class="med-spec-label">Quantity</span><span class="med-spec-val">{med_qty} pack(s)</span></div>'
            f'<div class="med-spec-row"><span class="med-spec-label">Expiry date</span><span class="med-spec-val">{med_exp}</span></div>'
            f'<div class="med-spec-row"><span class="med-spec-label">City or area</span><span class="med-spec-val">{med_city}</span></div>'
            f'<div class="med-spec-row"><span class="med-spec-label">Seller</span><span class="med-spec-val">{med_seller}</span></div>'
            f'<div class="med-spec-row"><span class="med-spec-label">Listed on</span><span class="med-spec-val">{med_date}</span></div>'
            f'<div class="med-spec-row"><span class="med-spec-label">Verification</span><span class="med-spec-val">Admin verified</span></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # 2. Under the data: Buy & Contact seller
    with st.container(key="med_actions_panel"):
        st.markdown('<div class="med-panel-heading">Buy this medicine</div>', unsafe_allow_html=True)
        if med_status != "Approved":
            st.info(f"This listing is currently {med_status}.")
            if user is not None:
                st.page_link("pages/3_My_Orders.py", label="View in My Orders")
        elif user is None:
            st.markdown(
                '<p class="med-sub-note">Sign in to order this medicine. A driver photographs the pack at pickup for a second admin check before delivery.</p>',
                unsafe_allow_html=True,
            )
            if st.button("Log in to buy", key="detail_login_to_buy", type="primary", use_container_width=True):
                open_login_popup()
        elif user["role"] in ("admin", "master_admin"):
            st.info("Admin accounts cannot place orders.")
        else:
            st.markdown(
                '<p class="med-sub-note">After you order, a driver photographs the pack at pickup for a second admin check before delivery.</p>',
                unsafe_allow_html=True,
            )
            if st.button("Buy medicine", key=f"detail_buy_{med_id}", type="primary", use_container_width=True):
                try:
                    order_id = create_order(medicine_id=med_id, buyer_id=user["id"])
                    st.success(
                        f"Order #{order_id} placed. A driver will photograph the pack at pickup "
                        "for admin review before delivery. Track it in My Orders."
                    )
                    st.rerun()
                except ValueError as exc:
                    st.error(str(exc))

        st.markdown('<div class="med-divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="med-panel-heading">Contact seller</div>', unsafe_allow_html=True)

        if user is None:
            st.markdown(
                f'<p class="med-sub-note">Sign in to message {med_seller} about this listing.</p>',
                unsafe_allow_html=True,
            )
            if st.button("Log in to contact seller", key="detail_login_to_contact", type="secondary", use_container_width=True):
                open_login_popup()
        else:
            seller_email = html.escape(str(med.get("contact_email") or med["donor_email"]))
            seller_phone = html.escape(str(med["contact_phone"])) if med.get("contact_phone") else ""
            phone_line = f"<br>Phone: {seller_phone}" if seller_phone else ""
            st.markdown(
                f'<p class="med-sub-note">Seller: {med_seller}<br>Email: {seller_email}{phone_line}</p>',
                unsafe_allow_html=True,
            )

            existing_msgs = get_seller_messages_for_listing(med_id, user["id"])
            if existing_msgs:
                for msg in existing_msgs:
                    sender = html.escape(str(msg["sender_name"]))
                    sent_at = html.escape(str(msg["created_at"]).replace("T", " ")[:16])
                    body = html.escape(str(msg["message"]))
                    st.markdown(
                        f'<div class="med-msg-item">'
                        f'<div class="med-msg-meta">{sender} · {sent_at}</div>'
                        f'<div class="med-msg-body">{body}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

            with st.form(f"contact_seller_form_{med_id}", clear_on_submit=True):
                msg_text = st.text_area(
                    "Message to seller",
                    placeholder="Ask about pickup timing, packaging, or expiry details.",
                    height=96,
                )
                if st.form_submit_button("Send message", type="secondary", use_container_width=True):
                    try:
                        create_seller_message(
                            medicine_id=med_id,
                            sender_id=user["id"],
                            recipient_id=int(med["donor_id"]),
                            message=msg_text,
                        )
                        st.success("Message sent to seller.")
                        st.rerun()
                    except ValueError as exc:
                        st.error(str(exc))

with right_col:
    # Right side: All pictures of the medicine
    photos: list[tuple[str, str]] = []
    if med.get("front_photo") and Path(str(med["front_photo"])).exists():
        photos.append(("Front of the pack", str(med["front_photo"])))
    if med.get("back_photo") and Path(str(med["back_photo"])).exists():
        photos.append(("Back of the pack", str(med["back_photo"])))
    if med.get("extra_photos"):
        try:
            extras = json.loads(med["extra_photos"])
        except (TypeError, ValueError):
            extras = []
        for idx, ex_path in enumerate(extras, start=1):
            if ex_path and Path(str(ex_path)).exists():
                photos.append((f"Extra photo {idx}", str(ex_path)))

    with st.container(key="med_photos_panel"):
        st.markdown(
            f'<div class="med-panel-heading">Medicine photos ({len(photos)})</div>',
            unsafe_allow_html=True,
        )
        if photos:
            for label, img_path in photos:
                st.markdown(f'<div class="med-photo-caption">{label}</div>', unsafe_allow_html=True)
                st.image(img_path, use_container_width=True)
                st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<p class="med-sub-note">No photos were uploaded for this listing yet.</p>'
                f'<div class="med-photo-wrap"><div class="med-photo-caption">Front of the pack</div>'
                f'<div class="photo-placeholder-box"><span style="color:#346EAA;">{ICON_CAMERA_SVG}</span>'
                f'<span>Front photo</span></div></div>'
                f'<div class="med-photo-wrap"><div class="med-photo-caption">Back of the pack</div>'
                f'<div class="photo-placeholder-box"><span style="color:#346EAA;">{ICON_CAMERA_SVG}</span>'
                f'<span>Back photo</span></div></div>',
                unsafe_allow_html=True,
            )

render_disclaimer()
