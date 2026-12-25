"""Page 6: Driver Pickup Check — Exact v2 Mockup (Pickup Photos + 4-Step Progress Bar)."""

from __future__ import annotations

import uuid
from pathlib import Path

import streamlit as st

from utils.auth import get_current_user, render_signed_out_gate, require_role
from utils.db import (
    UPLOADS_DIR,
    get_driver_orders_df,
    init_db,
    mark_order_delivered,
    submit_pickup_photos,
)
from utils.style import ICON_CAMERA_SVG, ICON_INFO_SVG, apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(page_title="Driver Pickup Check | Medicine Waste Reduction", page_icon="assets/logo_mark.png", layout="wide")
init_db()
apply_v2_theme()
render_topbar(right_status="Signed in as Driver")

if get_current_user() is None:
    render_signed_out_gate(
        page_title="Driver pickup check",
        subtitle="Upload pickup photos for admin verification before delivering an order.",
        steps_heading="How pickup checks work",
        steps=[
            ("Select your assigned order", "Open the order details at pickup before leaving."),
            ("Upload front and back photos", "An admin compares them with the original approved listing."),
            ("Deliver after approval", "Mark the order delivered once the admin approves the pickup check."),
        ],
        cta_heading="Sign in as a driver",
        cta_body="Use your driver account to view assigned pickups and submit verification photos.",
        cta_note=None,
        show_disclaimer=True,
        stop=True,
        key_prefix="driver",
    )

driver = require_role(("driver",), "Driver Pickup Check")

st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)

orders_df = get_driver_orders_df(driver["id"])
if orders_df.empty:
    st.info("No orders assigned for pickup right now.")
    render_disclaimer()
    st.stop()

# Order switcher
order_labels = {
    f"Order {int(r['id'])} — {r['medicine_name']} {r['strength']} ({r['status']})": int(r["id"])
    for _, r in orders_df.iterrows()
}
selected_label = st.selectbox("Select order", list(order_labels.keys()))
order_id = order_labels[selected_label]
order = orders_df[orders_df["id"] == order_id].iloc[0]
status = order["status"]

# Header row matching Mockup 5: "Order 1042: pickup check" on left, "Amoxicillin 500 mg, 1 pack" on right
h_left, h_right = st.columns([2.2, 1.0])
with h_left:
    st.markdown(f"<h1 style='margin-top:0.2rem;'>Order {order_id}: pickup check</h1>", unsafe_allow_html=True)
with h_right:
    st.markdown(
        f"<div style='text-align:right; font-size:1.02rem; font-weight:600; color:#0F1F17; padding-top:0.9rem;'>"
        f"{order['medicine_name']} {order['strength']}, {int(order['quantity'])} pack</div>",
        unsafe_allow_html=True,
    )

if status == "Held" and order["review_reason"]:
    st.error(f"Order held by admin: {order['review_reason']}. Do not deliver.")

# 3-column middle row matching Mockup 5: Front photo | Back photo | Light-blue instructions box
c1, c2, c3 = st.columns([1.05, 1.05, 1.0], gap="medium")

with c1:
    st.markdown(
        f'<div class="upload-slot-header"><span class="upload-slot-icon">{ICON_CAMERA_SVG}</span>'
        f'<div><div class="upload-slot-title">Front of the pack<span class="upload-slot-req">*</span></div>'
        f'<div class="upload-slot-helper">PNG, JPG, WEBP</div></div></div>',
        unsafe_allow_html=True,
    )
    if order["pickup_front_photo"] and Path(str(order["pickup_front_photo"])).exists():
        st.image(str(order["pickup_front_photo"]), caption="Uploaded front photo", use_container_width=True)
    front_upload = st.file_uploader(
        "Pickup front photo",
        type=["png", "jpg", "jpeg", "webp"],
        key=f"drv_front_{order_id}",
        label_visibility="collapsed",
    )

with c2:
    st.markdown(
        f'<div class="upload-slot-header"><span class="upload-slot-icon">{ICON_CAMERA_SVG}</span>'
        f'<div><div class="upload-slot-title">Back of the pack<span class="upload-slot-req">*</span></div>'
        f'<div class="upload-slot-helper">Show expiry date and batch · PNG, JPG, WEBP</div></div></div>',
        unsafe_allow_html=True,
    )
    if order["pickup_back_photo"] and Path(str(order["pickup_back_photo"])).exists():
        st.image(str(order["pickup_back_photo"]), caption="Uploaded back photo", use_container_width=True)
    back_upload = st.file_uploader(
        "Pickup back photo",
        type=["png", "jpg", "jpeg", "webp"],
        key=f"drv_back_{order_id}",
        label_visibility="collapsed",
    )

with c3:
    st.markdown(
        f'<div class="v2-card" style="background:#FFFFFF; border-top:3px solid #346EAA; min-height:165px;">'
        f'<div style="display:flex; align-items:center; gap:7px; font-weight:700; color:#346EAA; margin-bottom:0.45rem;">'
        f'{ICON_INFO_SVG}<span>Pickup instructions</span></div>'
        f'<p style="margin:0; font-size:0.88rem; color:#000000; line-height:1.55;">'
        f'Take both photos before you leave the pickup. An admin compares them with the approved listing. '
        f'<strong>Do not deliver until approved.</strong></p></div>',
        unsafe_allow_html=True,
    )

# Action buttons depending on status
st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
a1, a2 = st.columns([1.1, 3.0])
with a1:
    if status in ("Purchased", "Held"):
        if st.button("Send to admin", type="primary", use_container_width=True):
            if front_upload is None or back_upload is None:
                st.error("Please upload both the front and back photos of the pack before sending to admin.")
            else:
                UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
                f_ext = front_upload.name.split(".")[-1].lower()
                b_ext = back_upload.name.split(".")[-1].lower()
                f_path = UPLOADS_DIR / f"pickup_front_{order_id}_{uuid.uuid4().hex[:8]}.{f_ext}"
                b_path = UPLOADS_DIR / f"pickup_back_{order_id}_{uuid.uuid4().hex[:8]}.{b_ext}"
                f_path.write_bytes(front_upload.getvalue())
                b_path.write_bytes(back_upload.getvalue())
                submit_pickup_photos(order_id, driver["id"], str(f_path), str(b_path))
                st.success(f"Pickup photos sent for Order {order_id}. Waiting for admin approval.")
                st.rerun()
    elif status == "Pickup photos sent":
        st.info("Photos sent — waiting for admin approval before delivery.")
    elif status == "Admin approved":
        if st.button("Mark as Delivered", type="primary", use_container_width=True):
            mark_order_delivered(order_id)
            st.success(f"Order {order_id} marked Delivered!")
            st.rerun()
    elif status == "Delivered":
        st.success("Order delivered.")

# Bottom 4-step progress tracker matching Mockup 5 pixel-for-pixel!
# Step states: dark green (#14532D) completed, lavender (#B7A6E8) current/pending, light blue (#BFE3F5) upcoming
step_index = {
    "Purchased": 1,
    "Pickup photos sent": 3,
    "Held": 3,
    "Admin approved": 4,
    "Delivered": 5,
}.get(status, 1)

steps_meta = [
    (1, "Picked up"),
    (2, "Photos sent"),
    (3, "Admin approval"),
    (4, "Delivered"),
]

circles_html = []
for num, label in steps_meta:
    if num < step_index:
        bg, fg = "#346EAA", "#FFFFFF"
    elif num == step_index:
        bg, fg = "#000000", "#FFFFFF"
    else:
        bg, fg = "#96B5D8", "#000000"
    circles_html.append(
        f"""
        <div style="display:flex; flex-direction:column; align-items:center; gap:8px;">
            <div style="width:34px; height:34px; border-radius:50%; background:{bg}; color:{fg};
                        display:flex; align-items:center; justify-content:center; font-weight:800; font-size:0.9rem;">
                {num}
            </div>
            <div style="font-size:0.86rem; font-weight:600; color:#0F1F17;">{label}</div>
        </div>
        """
    )

st.html(
    f"""
    <div style="margin-top:3.2rem; border-top:1px solid #6B8A78; padding-top:1.4rem;
                display:grid; grid-template-columns:repeat(4, 1fr); gap:12px;">
        {''.join(circles_html)}
    </div>
    """
)

render_disclaimer()
