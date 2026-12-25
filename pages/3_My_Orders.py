"""Page 3: My Orders and Donations — Trace Status of Donated & Bought Medicines."""

from __future__ import annotations

import streamlit as st

from utils.auth import get_current_user, render_signed_out_gate, require_role
from utils.db import get_user_donations_df, get_user_orders_df, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(page_title="My Orders & Donations | Medicine Waste Reduction", page_icon="assets/logo_mark.png", layout="wide")
init_db()
apply_v2_theme()
render_topbar()

if get_current_user() is None:
    render_signed_out_gate(
        page_title="My Orders and Donations",
        subtitle="Track every medicine you have donated or purchased in one place.",
        steps_heading="What you can track",
        steps=[
            ("Donation status", "See whether your submitted packs are pending review, approved, or rejected."),
            ("Order progress", "Follow each purchase from pickup verification through delivery."),
        ],
        cta_heading="Sign in to view your history",
        cta_body="Log in to see your donations, active orders, and any admin notes.",
        cta_note="Takes about two minutes.",
        show_disclaimer=True,
        stop=True,
        key_prefix="orders",
    )

user = require_role(("user", "driver"), "My Orders and Donations")

st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)
st.title("My Orders and Donations")
st.markdown(f"Signed in as **{user['name']}** ({user['email']}). Track every medicine you have donated or bought.")

tab_don, tab_ord = st.tabs(["My Donations", "My Purchases (Orders)"])

with tab_don:
    don_df = get_user_donations_df(user["id"])
    if don_df.empty:
        st.info("You haven't donated any medicines yet.")
        st.page_link("pages/1_Donate.py", label="Donate a medicine →")
    else:
        for _, m in don_df.iterrows():
            reason_html = ""
            if m["status"] == "Rejected" and m["review_reason"]:
                reason_html = (
                    f'<div style="margin-top:0.55rem; padding:0.6rem 0.85rem; background:#FEE2E2; '
                    f'border-radius:8px; color:#991B1B; font-size:0.88rem;">'
                    f'<strong>Admin note:</strong> {m["review_reason"]}</div>'
                )
            st.html(
                f"""
                <div class="v2-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                        <strong style="font-size:1.08rem;">{m['medicine_name']} {m['strength']}</strong>
                        {status_pill(m['status'])}
                    </div>
                    <p style="margin:0.45rem 0 0; font-size:0.9rem; color:#365245;">
                        Quantity: {m['quantity']} · Expiry: {m['expiry_date']} · City: {m['city_area']} · Submitted: {m['created_at'][:10]}
                    </p>
                    {reason_html}
                </div>
                """
            )

with tab_ord:
    ord_df = get_user_orders_df(user["id"])
    if ord_df.empty:
        st.info("You haven't purchased any medicines yet.")
        st.page_link("pages/2_Buy.py", label="Browse approved medicines →")
    else:
        for _, o in ord_df.iterrows():
            reason_html = ""
            if o["status"] == "Held" and o["review_reason"]:
                reason_html = (
                    f'<div style="margin-top:0.55rem; padding:0.6rem 0.85rem; background:#FEE2E2; '
                    f'border-radius:8px; color:#991B1B; font-size:0.88rem;">'
                    f'<strong>Order held by admin:</strong> {o["review_reason"]}</div>'
                )
            st.html(
                f"""
                <div class="v2-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                        <strong style="font-size:1.08rem;">Order #{o['id']} · {o['medicine_name']} {o['strength']}</strong>
                        {status_pill(o['status'])}
                    </div>
                    <p style="margin:0.45rem 0 0; font-size:0.9rem; color:#365245;">
                        Quantity: {o['quantity']} pack(s) · Expiry: {o['expiry_date']} · City: {o['city_area']} · Ordered: {o['created_at'][:10]}
                    </p>
                    <p style="margin:0.3rem 0 0; font-size:0.84rem; color:#4A6357;">
                        Lifecycle: Purchased → Pickup photos sent → Admin approved → Delivered
                    </p>
                    {reason_html}
                </div>
                """
            )

render_disclaimer()
