"""Page 7: Medicine Listings — All Donor Listings for a Selected Medicine."""

from __future__ import annotations

import html
import json
from pathlib import Path

import streamlit as st

from utils.auth import get_current_user, open_login_popup
from utils.db import (
    create_order,
    create_seller_message,
    get_approved_medicines_by_name,
    get_medicine_by_id,
    get_seller_messages_for_listing,
    init_db,
)
from utils.style import ICON_CAMERA_SVG, apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(
    page_title="Medicine listings | Medicine Waste Reduction",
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
  margin-bottom: 12px !important;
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
.med-page-header {
  margin: 0 0 24px;
}
.med-page-title {
  font-size: 32px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  letter-spacing: -0.015em !important;
  color: #000000 !important;
  margin: 0 0 6px !important;
}
.med-page-sub {
  font-size: 15px !important;
  color: #4A5560 !important;
  margin: 0 !important;
}
.med-listing-banner {
  font-size: 14px !important;
  font-weight: 600 !important;
  color: #346EAA !important;
  margin: 28px 0 12px !important;
  padding-top: 20px;
  border-top: 1px solid #D5D7DD;
}
.med-listing-banner-first {
  margin-top: 8px !important;
  padding-top: 0;
  border-top: none;
}
[class*="st-key-med_data_panel_"],
[class*="st-key-med_actions_panel_"],
[class*="st-key-med_photos_panel_"] {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 24px !important;
  box-shadow: none !important;
  margin-bottom: 16px !important;
}
.med-detail-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 16px;
}
.med-detail-title-row {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
}
.med-detail-title {
  font-size: 22px !important;
  font-weight: 600 !important;
  line-height: 1.25 !important;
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
  padding: 10px 0;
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
  font-size: 17px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  line-height: 1.35 !important;
  margin: 0 0 10px !important;
}
.med-sub-note {
  font-size: 14px !important;
  color: #4A5560 !important;
  line-height: 1.5 !important;
  margin: 0 0 14px !important;
}
.med-divider {
  border-top: 1px solid #E3E5EA;
  margin: 18px 0;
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
[class*="st-key-med_actions_panel_"] button[data-testid="stBaseButton-primary"],
[class*="st-key-med_actions_panel_"] button[data-testid="baseButton-primary"],
[class*="st-key-med_actions_panel_"] .stButton > button[kind="primary"] {
  border-radius: 8px !important;
  min-height: 44px !important;
  font-size: 15px !important;
  font-weight: 600 !important;
}
[class*="st-key-med_actions_panel_"] button[data-testid="stBaseButton-secondary"],
[class*="st-key-med_actions_panel_"] button[data-testid="baseButton-secondary"],
[class*="st-key-med_actions_panel_"] .stButton > button[kind="secondary"],
[class*="st-key-med_actions_panel_"] .stFormSubmitButton > button {
  border-radius: 8px !important;
  min-height: 42px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
}
[class*="st-key-med_actions_panel_"] [data-testid="stForm"] {
  border: none !important;
  padding: 0 !important;
  background: transparent !important;
}
[class*="st-key-med_actions_panel_"] .stTextArea [data-baseweb="textarea"] {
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
  margin-bottom: 18px;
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

med_name_param = st.session_state.get("selected_medicine_name") or st.query_params.get("name")
if not med_name_param:
    raw_id = st.session_state.get("selected_medicine_id") or st.query_params.get("id")
    if raw_id is not None:
        try:
            fallback = get_medicine_by_id(int(str(raw_id)))
            if fallback:
                med_name_param = fallback["medicine_name"]
        except ValueError:
            med_name_param = None

if not med_name_param:
    st.info("Select a medicine from the Buy page to view all available donor listings and photos.")
    st.page_link("pages/2_Buy.py", label="Go to Buy medicine")
    render_disclaimer()
    st.stop()

listings = get_approved_medicines_by_name(str(med_name_param))
user = get_current_user()

if st.session_state.get("order_placed_notice"):
    st.success(st.session_state.pop("order_placed_notice"))
    if user is not None:
        st.page_link("pages/3_My_Orders.py", label="Track in My Orders")

if not listings:
    st.markdown(
        f'<div class="med-page-header">'
        f'<div class="med-page-title">{html.escape(str(med_name_param))}</div>'
        f'<p class="med-page-sub">No approved listings are currently available for this medicine.</p>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.page_link("pages/2_Buy.py", label="Browse other approved medicines")
    render_disclaimer()
    st.stop()

total_packs = sum(int(m["quantity"]) for m in listings)
seller_label = "seller" if len(listings) == 1 else "sellers"
st.markdown(
    f'<div class="med-page-header">'
    f'<div class="med-page-title">{html.escape(str(listings[0]["medicine_name"]))}</div>'
    f'<p class="med-page-sub">{len(listings)} approved listing(s) from {seller_label} · {total_packs} total pack(s) available</p>'
    f'</div>',
    unsafe_allow_html=True,
)

all_cities = sorted({str(m["city_area"]).strip() for m in listings if m.get("city_area")})
if len(all_cities) > 1:
    chosen_city = st.selectbox("Filter by city or area", ["All cities"] + all_cities, key="detail_city_filter")
    if chosen_city != "All cities":
        listings = [m for m in listings if str(m["city_area"]).strip() == chosen_city]

for idx, med in enumerate(listings, start=1):
    med_id = int(med["id"])
    med_name = html.escape(str(med["medicine_name"]))
    med_strength = html.escape(str(med["strength"]))
    med_qty = int(med["quantity"])
    med_exp = html.escape(str(med["expiry_date"]))
    med_city = html.escape(str(med["city_area"]))
    med_seller = html.escape(str(med.get("contact_name") or med["donor_name"]))
    med_date = html.escape(str(med["created_at"])[:10])
    med_status = str(med["status"])

    banner_cls = "med-listing-banner med-listing-banner-first" if idx == 1 else "med-listing-banner"
    st.markdown(
        f'<div class="{banner_cls}">Listing {idx} of {len(listings)} · Donated by {med_seller} ({med_city})</div>',
        unsafe_allow_html=True,
    )

    left_col, right_col = st.columns([1.05, 1.15], gap="large")

    with left_col:
        # 1. Medicine data
        with st.container(key=f"med_data_panel_{med_id}"):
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
        with st.container(key=f"med_actions_panel_{med_id}"):
            st.markdown('<div class="med-panel-heading">Buy from this seller</div>', unsafe_allow_html=True)
            if user is None:
                st.markdown(
                    '<p class="med-sub-note">Sign in to order this pack. A driver photographs the pack at pickup for a second admin check before delivery.</p>',
                    unsafe_allow_html=True,
                )
                if st.button("Log in to buy", key=f"detail_login_buy_{med_id}", type="primary", use_container_width=True):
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
                        st.session_state["order_placed_notice"] = (
                            f"Order #{order_id} placed. A driver will photograph the pack at pickup "
                            "for admin review before delivery."
                        )
                        st.rerun()
                    except ValueError as exc:
                        st.error(str(exc))

            st.markdown('<div class="med-divider"></div>', unsafe_allow_html=True)
            st.markdown('<div class="med-panel-heading">Contact seller</div>', unsafe_allow_html=True)

            if user is None:
                st.markdown(
                    f'<p class="med-sub-note">Sign in to view contact details and message {med_seller}.</p>',
                    unsafe_allow_html=True,
                )
                if st.button("Log in to contact seller", key=f"detail_login_contact_{med_id}", type="secondary", use_container_width=True):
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
                        height=88,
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
            for ex_idx, ex_path in enumerate(extras, start=1):
                if ex_path and Path(str(ex_path)).exists():
                    photos.append((f"Extra photo {ex_idx}", str(ex_path)))

        with st.container(key=f"med_photos_panel_{med_id}"):
            st.markdown(
                f'<div class="med-panel-heading">Medicine photos ({len(photos)})</div>',
                unsafe_allow_html=True,
            )
            if photos:
                for label, img_path in photos:
                    st.markdown(f'<div class="med-photo-caption">{label}</div>', unsafe_allow_html=True)
                    st.image(img_path, use_container_width=True)
                    st.markdown('<div style="height:14px;"></div>', unsafe_allow_html=True)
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
