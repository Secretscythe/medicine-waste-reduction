"""Page 3: Donation Request Management — NGO Requests & Donor Approval Lifecycle."""

from __future__ import annotations

import streamlit as st

from utils.db import (
    create_request,
    get_donations_df,
    get_organizations_df,
    get_requests_df,
    init_db,
    update_request_status,
)
from utils.ui import apply_custom_theme, expiry_pill_html, render_disclaimer, render_top_navbar, status_pill_html

st.set_page_config(page_title="Donation Requests | MedShare", page_icon="🤝", layout="wide")
init_db()
apply_custom_theme()
render_top_navbar(active="Requests", dark=False)

st.title("Donation Requests & Hand-over Tracking")
st.markdown(
    "Lifecycle: **Listed → Requested → Accepted → Completed** (or Declined / Cancelled). "
    "Both donors and verified organizations can track every step clearly."
)

tab_manage, tab_create = st.tabs(["Manage Active & Past Requests", "Request a Listed Medicine (NGO)"])

with tab_manage:
    reqs_df = get_requests_df()
    status_filter = st.multiselect(
        "Filter by request status",
        ["Pending", "Accepted", "Completed", "Declined", "Cancelled"],
        default=["Pending", "Accepted", "Completed"],
    )

    if reqs_df.empty:
        st.info("No donation requests yet. Switch to 'Request a Listed Medicine (NGO)' to create one.")
    else:
        shown = reqs_df[reqs_df["request_status"].isin(status_filter)] if status_filter else reqs_df
        if shown.empty:
            st.info("No requests match the selected statuses.")
        else:
            for _, r in shown.iterrows():
                exp_badge = expiry_pill_html(r["expiry_band"], f"Expires {r['expiry_date']} ({r['days_left']}d)")
                req_badge = status_pill_html(r["request_status"])
                st.markdown(
                    f"""
                    <div class="med-card">
                        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; align-items:center;">
                            <div>
                                <strong style="font-size:1.1rem; color:#14532D;">
                                    Request #{r['request_id']} · {r['medicine_name']} ({r['strength']})
                                </strong>
                                <span style="color:#466355; font-size:0.9rem;"> — Qty: {r['quantity']} · {r['category']}</span>
                            </div>
                            <div>{req_badge} {exp_badge}</div>
                        </div>
                        <p style="margin:0.55rem 0 0.25rem; font-size:0.92rem; color:#223B2F;">
                            <strong>Requesting NGO:</strong> {r['organization_name']} ({r['organization_city']}) ·
                            <strong>Donor:</strong> {r['donor_name']} ({r['donation_city']})
                        </p>
                        <p style="margin:0.2rem 0 0; font-size:0.88rem; color:#4A6659;">
                            <strong>Notes:</strong> {r['notes'] or 'No notes provided.'}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                # Action buttons depending on current status
                req_id = int(r["request_id"])
                status = r["request_status"]
                if status == "Pending":
                    b1, b2, _ = st.columns([1, 1, 4])
                    if b1.button("Accept Request", key=f"acc_{req_id}", type="primary"):
                        update_request_status(req_id, "Accepted")
                        st.success(f"Request #{req_id} accepted! Coordinate pickup/delivery with {r['organization_name']}.")
                        st.rerun()
                    if b2.button("Decline", key=f"dec_{req_id}"):
                        update_request_status(req_id, "Declined")
                        st.info(f"Request #{req_id} declined. Medicine returned to Listed.")
                        st.rerun()
                elif status == "Accepted":
                    b1, b2, _ = st.columns([1.3, 1, 3.7])
                    if b1.button("Mark Hand-over Completed ✓", key=f"comp_{req_id}", type="primary"):
                        update_request_status(req_id, "Completed")
                        st.success(f"Donation for Request #{req_id} marked Completed! Thank you for reducing medicine waste.")
                        st.rerun()
                    if b2.button("Cancel Request", key=f"canc_{req_id}"):
                        update_request_status(req_id, "Cancelled")
                        st.warning(f"Request #{req_id} cancelled. Medicine returned to Listed.")
                        st.rerun()

with tab_create:
    st.subheader("Submit a Donation Request as a Verified NGO")
    donations_df = get_donations_df(include_private=False, include_expired=False)
    available_df = donations_df[donations_df["status"] == "Listed"] if not donations_df.empty else donations_df
    verified_orgs = get_organizations_df(verified_only=True)

    if available_df.empty:
        st.info("There are currently no available 'Listed' medicines to request.")
    elif verified_orgs.empty:
        st.warning("No verified organizations are registered yet.")
    else:
        with st.form("new_request_form", clear_on_submit=True):
            org_options = {
                f"{row['name']} ({row['city']})": int(row["id"])
                for _, row in verified_orgs.iterrows()
            }
            don_options = {
                f"#{row['id']} · {row['medicine_name']} {row['strength']} (Qty {row['quantity']}, {row['city']}, Exp {row['expiry_date']})": int(row["id"])
                for _, row in available_df.iterrows()
            }

            chosen_org_label = st.selectbox("Select your verified organization *", list(org_options.keys()))
            chosen_don_label = st.selectbox("Select an available medicine *", list(don_options.keys()))
            notes = st.text_area(
                "Pickup / drop-off coordination notes",
                placeholder="e.g., We can arrange pickup on Tuesday between 2–5 PM or accept drop-off at reception.",
            )

            submitted = st.form_submit_button("Send Donation Request", type="primary")
            if submitted:
                try:
                    new_req_id = create_request(
                        donation_id=don_options[chosen_don_label],
                        organization_id=org_options[chosen_org_label],
                        notes=notes,
                    )
                    st.success(f"Request #{new_req_id} sent! The donor can now review and accept it.")
                    st.rerun()
                except ValueError as exc:
                    st.error(str(exc))

render_disclaimer()
