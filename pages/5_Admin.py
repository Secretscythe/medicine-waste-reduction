"""Page 5: Restricted Admin Panel — Verify NGOs & Review Listings."""

from __future__ import annotations

import os

import streamlit as st

from utils.db import (
    get_donations_df,
    get_organizations_df,
    init_db,
    set_donation_review_status,
    set_organization_verified,
    sync_expired_donations,
)
from utils.ui import apply_custom_theme, render_disclaimer, render_top_navbar, status_pill_html

st.set_page_config(page_title="Admin Panel | MedShare", page_icon="🛡️", layout="wide")
init_db()
apply_custom_theme()
render_top_navbar(active="Admin", dark=False)

ADMIN_PASSCODE = os.environ.get("ADMIN_PASSCODE", "admin123")

st.title("Admin Verification & Moderation")
st.markdown("Restricted area for verifying charitable organizations and reviewing medicine listings.")

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

if not st.session_state.is_admin:
    with st.form("admin_login"):
        st.info("Prototype demo passcode: `admin123` (override via `ADMIN_PASSCODE` environment variable).")
        pw = st.text_input("Admin passcode", type="password")
        if st.form_submit_button("Sign In as Admin", type="primary"):
            if pw == ADMIN_PASSCODE:
                st.session_state.is_admin = True
                st.rerun()
            else:
                st.error("Incorrect passcode.")
    render_disclaimer()
    st.stop()

top_l, top_r = st.columns([5, 1])
with top_r:
    if st.button("Sign Out"):
        st.session_state.is_admin = False
        st.rerun()

tab_orgs, tab_listings, tab_tools = st.tabs(["Verify Organizations", "Review Medicine Listings", "Maintenance"])

with tab_orgs:
    orgs_df = get_organizations_df(verified_only=False)
    st.caption(f"Total organizations: {len(orgs_df)} ({int(orgs_df['verified'].sum()) if not orgs_df.empty else 0} verified)")
    for _, org in orgs_df.iterrows():
        org_id = int(org["id"])
        is_ver = bool(org["verified"])
        badge = '<span class="pill pill-green">Verified ✓</span>' if is_ver else '<span class="pill pill-amber">Pending Verification</span>'
        st.markdown(
            f"""
            <div class="med-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <strong style="font-size:1.05rem; color:#14532D;">{org['name']}</strong>
                    {badge}
                </div>
                <p style="margin:0.35rem 0 0; font-size:0.9rem; color:#2B4538;">
                    {org['address']}, {org['city']} · {org['contact']} · <em>{org['accepted_categories']}</em>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, _ = st.columns([1.4, 5])
        if not is_ver:
            if c1.button("Verify Organization ✓", key=f"ver_{org_id}", type="primary"):
                set_organization_verified(org_id, True)
                st.success(f"{org['name']} is now verified and visible in the NGO Directory.")
                st.rerun()
        else:
            if c1.button("Revoke Verification", key=f"unver_{org_id}"):
                set_organization_verified(org_id, False)
                st.warning(f"Verification revoked for {org['name']}.")
                st.rerun()

with tab_listings:
    all_donations = get_donations_df(include_private=True, include_expired=True)
    review_filter = st.selectbox("Filter by review status", ["All", "Pending", "Approved", "Rejected"])
    shown = all_donations if review_filter == "All" else all_donations[all_donations["review_status"] == review_filter]

    if shown.empty:
        st.info("No listings in this review state.")
    else:
        for _, d in shown.iterrows():
            d_id = int(d["id"])
            st.markdown(
                f"""
                <div class="med-card">
                    <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
                        <strong style="color:#14532D;">
                            #{d_id} · {d['medicine_name']} ({d['strength']}) — Qty {d['quantity']}
                        </strong>
                        <div>{status_pill_html(d['status'])} {status_pill_html(d['review_status'])}</div>
                    </div>
                    <p style="margin:0.4rem 0 0; font-size:0.9rem; color:#2B4538;">
                        <strong>Category:</strong> {d['category']} · <strong>Expiry:</strong> {d['expiry_date']} ({d['days_left']}d) ·
                        <strong>City:</strong> {d['city']}
                    </p>
                    <p style="margin:0.2rem 0 0; font-size:0.86rem; color:#4A6659;">
                        <strong>Donor (Private):</strong> {d['donor_name']} · {d['donor_contact']} · {d['packaging_condition']}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            a1, a2, _ = st.columns([1, 1, 4.5])
            if d["review_status"] != "Approved":
                if a1.button("Approve", key=f"app_d_{d_id}", type="primary"):
                    set_donation_review_status(d_id, "Approved")
                    st.rerun()
            if d["review_status"] != "Rejected":
                if a2.button("Reject", key=f"rej_d_{d_id}"):
                    set_donation_review_status(d_id, "Rejected")
                    st.rerun()

with tab_tools:
    st.subheader("Expiry Sweep")
    st.write("Expired items are automatically marked Expired on every page load. You can also trigger a manual sweep here.")
    if st.button("Run Expiry Sweep Now", type="primary"):
        count = sync_expired_donations()
        st.success(f"Expiry sweep complete. Marked {count} expired listing(s).")

render_disclaimer()
