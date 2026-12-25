"""Page 5: Admin Review Queue — Exact v2 Mockup (Donations + Driver Pickup Photos)."""

from __future__ import annotations

import json
from pathlib import Path

import streamlit as st

from utils.auth import get_current_user, is_master_admin, render_admin_signed_out_gate, require_role
from utils.db import (
    appoint_admin_by_email,
    create_user,
    get_admin_requests_df,
    get_all_users_df,
    get_pending_medicines_df,
    get_pending_order_reviews_df,
    init_db,
    record_review,
    review_admin_request,
    set_user_role,
)
from utils.style import ICON_CAMERA_SVG, apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(page_title="Admin Review Queue | Medicine Waste Reduction", page_icon="assets/logo_mark.png", layout="wide")
init_db()
apply_v2_theme()
render_topbar(right_status="Admin: review queue")

if get_current_user() is None:
    render_admin_signed_out_gate()

admin = require_role(("admin", "master_admin"), "Admin Review Queue")

# Light-blue left queue panel styling matching Mockup 4
st.markdown(
    '<style>.queue-panel-wrap { background: #FFFFFF; border: 1px solid rgba(0,0,0,0.16); padding: 1.15rem 1rem; }</style>',
    unsafe_allow_html=True,
)

# Build unified review queue: pending donations + pending driver pickup checks
pending_meds = get_pending_medicines_df()
pending_orders = get_pending_order_reviews_df()

queue: list[dict] = []
for _, m in pending_meds.iterrows():
    queue.append(
        {
            "key": f"med_{m['id']}",
            "target_type": "Medicine",
            "target_id": int(m["id"]),
            "title": f"{m['medicine_name']} {m['strength']}",
            "subtitle": "Donation photos",
            "heading": f"{m['medicine_name']} {m['strength']}: donation",
            "meta": f"Donor: {m['donor_name']} · Qty: {m['quantity']} · Expiry: {m['expiry_date']} · City: {m['city_area']}",
            "front_photo": m["front_photo"],
            "back_photo": m["back_photo"],
            "extra_photos": json.loads(m["extra_photos"]) if "extra_photos" in m.index and m["extra_photos"] else [],
            "listing_front": None,
            "listing_back": None,
        }
    )
for _, o in pending_orders.iterrows():
    queue.append(
        {
            "key": f"ord_{o['id']}",
            "target_type": "Order",
            "target_id": int(o["id"]),
            "title": f"Order {o['id']}",
            "subtitle": "Driver pickup photos",
            "heading": f"Order {o['id']}: driver pickup check ({o['medicine_name']} {o['strength']})",
            "meta": f"Buyer: {o['buyer_name']} · Driver: {o['driver_name'] or 'Assigned'} · Expiry: {o['expiry_date']} · City: {o['city_area']}",
            "front_photo": o["pickup_front_photo"],
            "back_photo": o["pickup_back_photo"],
            "listing_front": o["listing_front_photo"],
            "listing_back": o["listing_back_photo"],
        }
    )

st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)

if "admin_selected_key" not in st.session_state or st.session_state["admin_selected_key"] not in [q["key"] for q in queue]:
    st.session_state["admin_selected_key"] = queue[0]["key"] if queue else None

left_col, right_col = st.columns([0.85, 1.85], gap="large")

with left_col:
    st.html(
        f'<div class="queue-panel-wrap">'
        f'<div style="font-size:1.02rem; font-weight:800; color:#0F1F17; margin-bottom:0.85rem;">'
        f'Waiting for review ({len(queue)})</div>'
    )
    if not queue:
        st.info("All caught up! No items waiting for review.")
    else:
        for item in queue:
            is_sel = item["key"] == st.session_state["admin_selected_key"]
            card_cls = "v2-card-active" if is_sel else "v2-card"
            st.html(
                f"""
                <div class="{card_cls}" style="margin-bottom:0.4rem;">
                    <div style="font-weight:800; font-size:0.98rem; color:#0F1F17;">{item['title']}</div>
                    <div style="font-size:0.86rem; color:#233B2E; margin-top:2px;">{item['subtitle']}</div>
                </div>
                """
            )
            if not is_sel:
                if st.button(f"Review {item['title']}", key=f"sel_{item['key']}", type="secondary", use_container_width=True):
                    st.session_state["admin_selected_key"] = item["key"]
                    st.rerun()
    st.html("</div>")

with right_col:
    selected = next((q for q in queue if q["key"] == st.session_state["admin_selected_key"]), None)
    if selected is None:
        st.subheader("No pending items to review")
        st.write("When a donor submits a medicine or a driver uploads pickup photos, it will appear here.")
    else:
        st.markdown(f"<h1 style='margin-top:0; margin-bottom:0.35rem;'>{selected['heading']}</h1>", unsafe_allow_html=True)
        st.caption(selected["meta"])

        # Side-by-side Front & Back dashed-green photo boxes matching Mockup 4
        ph1, ph2 = st.columns(2, gap="medium")
        with ph1:
            if selected["front_photo"] and Path(str(selected["front_photo"])).exists():
                st.image(str(selected["front_photo"]), caption="Front photo", use_container_width=True)
            else:
                st.markdown(
                    f'<div class="photo-placeholder-box"><span style="color:#346EAA;">{ICON_CAMERA_SVG}</span>'
                    f'<span>Front photo</span></div>',
                    unsafe_allow_html=True,
                )
        with ph2:
            if selected["back_photo"] and Path(str(selected["back_photo"])).exists():
                st.image(str(selected["back_photo"]), caption="Back photo", use_container_width=True)
            else:
                st.markdown(
                    f'<div class="photo-placeholder-box"><span style="color:#346EAA;">{ICON_CAMERA_SVG}</span>'
                    f'<span>Back photo</span></div>',
                    unsafe_allow_html=True,
                )

        if selected.get("extra_photos"):
            valid_extra = [p for p in selected["extra_photos"] if Path(str(p)).exists()]
            if valid_extra:
                st.markdown("**Extra photos**")
                ecols = st.columns(min(len(valid_extra), 3), gap="small")
                for idx_ex, ex_p in enumerate(valid_extra):
                    with ecols[idx_ex % len(ecols)]:
                        st.image(str(ex_p), caption=f"Extra photo {idx_ex + 1}", use_container_width=True)

        if selected["target_type"] == "Order" and (selected["listing_front"] or selected["listing_back"]):
            with st.expander("Compare with original approved listing photos"):
                oc1, oc2 = st.columns(2)
                if selected["listing_front"] and Path(str(selected["listing_front"])).exists():
                    oc1.image(str(selected["listing_front"]), caption="Approved listing — Front", use_container_width=True)
                if selected["listing_back"] and Path(str(selected["listing_back"])).exists():
                    oc2.image(str(selected["listing_back"]), caption="Approved listing — Back", use_container_width=True)

        # 3 Admin verification checkboxes matching Mockup 4
        st.markdown("<div style='height:0.4rem;'></div>", unsafe_allow_html=True)
        chk1 = st.checkbox("Expiry date is readable and still in the future", key=f"c1_{selected['key']}")
        chk2 = st.checkbox("Sealed, in original packaging", key=f"c2_{selected['key']}")
        chk3 = st.checkbox("Pack looks genuine, not tampered with", key=f"c3_{selected['key']}")

        reason = st.text_input(
            "Reason (required if rejecting)",
            placeholder="Add a note for the donor" if selected["target_type"] == "Medicine" else "Add a note for the driver & buyer",
            key=f"reason_{selected['key']}",
        )

        st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
        b1, b2, _ = st.columns([0.85, 0.95, 2.5], gap="small")
        with b1:
            if st.button("Reject", key=f"rej_{selected['key']}", type="secondary", use_container_width=True):
                try:
                    record_review(
                        target_type=selected["target_type"],
                        target_id=selected["target_id"],
                        reviewer_id=admin["id"],
                        decision="Rejected",
                        reason=reason,
                    )
                    st.warning(f"Rejected {selected['title']}.")
                    st.rerun()
                except ValueError as exc:
                    st.error(str(exc))
        with b2:
            if st.button("Approve", key=f"app_{selected['key']}", type="primary", use_container_width=True):
                if not (chk1 and chk2 and chk3):
                    st.error("Please tick all three verification checkboxes before approving.")
                else:
                    record_review(
                        target_type=selected["target_type"],
                        target_id=selected["target_id"],
                        reviewer_id=admin["id"],
                        decision="Approved",
                        reason=reason,
                    )
                    st.success(f"Approved {selected['title']}!")
                    st.rerun()

# Master Admin only: Admin Requests & Appoint Admin by Email
if is_master_admin(admin):
    st.markdown("---")
    pending_reqs = get_admin_requests_df(status="Pending")
    all_reqs = get_admin_requests_df()
    st.subheader(f"Admin Access Requests ({len(pending_reqs)} pending)")

    if pending_reqs.empty:
        st.info("No pending admin access requests.")
    else:
        for _, req in pending_reqs.iterrows():
            req_id = int(req["id"])
            with st.container(border=True):
                st.markdown(
                    f"**{req['applicant_name']}** ({req['applicant_type']}) — "
                    f"Contact: `{req['contact_email']}` · Account: `{req['account_email']}` · "
                    f"Submitted: {str(req['created_at'])[:10]}"
                )
                st.markdown(f"Reason: {req['reason']}")
                rb1, rb2, _ = st.columns([0.9, 0.9, 3.0], gap="small")
                with rb1:
                    if st.button("Approve", key=f"approve_req_{req_id}", type="primary", use_container_width=True):
                        actor = get_current_user()
                        if not is_master_admin(actor):
                            st.error("Only master_admin can approve admin requests.")
                        else:
                            try:
                                review_admin_request(req_id, "Approved", actor_id=actor["id"])
                                st.success(f"Approved {req['applicant_name']} as admin.")
                                st.rerun()
                            except (ValueError, PermissionError) as exc:
                                st.error(str(exc))
                with rb2:
                    if st.button("Deny", key=f"deny_req_{req_id}", type="secondary", use_container_width=True):
                        actor = get_current_user()
                        if not is_master_admin(actor):
                            st.error("Only master_admin can deny admin requests.")
                        else:
                            try:
                                review_admin_request(req_id, "Denied", actor_id=actor["id"])
                                st.warning(f"Denied admin request for {req['applicant_name']}.")
                                st.rerun()
                            except (ValueError, PermissionError) as exc:
                                st.error(str(exc))

    with st.expander(f"All admin requests ({len(all_reqs)})"):
        if all_reqs.empty:
            st.caption("No admin requests yet.")
        else:
            st.dataframe(
                all_reqs[["id", "applicant_name", "applicant_type", "contact_email", "status", "created_at"]],
                use_container_width=True,
                hide_index=True,
            )

    st.markdown("**Appoint Existing User as Admin**")
    with st.form("appoint_admin_form", clear_on_submit=True):
        appoint_email = st.text_input("Existing user's email", placeholder="user@example.com")
        if st.form_submit_button("Appoint as Admin", type="primary"):
            actor = get_current_user()
            if not is_master_admin(actor):
                st.error("Only master_admin can appoint admins.")
            elif not appoint_email.strip():
                st.error("Please enter an email address.")
            else:
                try:
                    appointed = appoint_admin_by_email(appoint_email, actor_id=actor["id"])
                    st.success(f"{appointed['name']} ({appointed['email']}) is now an admin.")
                    st.rerun()
                except (ValueError, PermissionError) as exc:
                    st.error(str(exc))

# Staff & Driver role management (Section 4 & 5: Admin accounts created by master_admin; Admin marks Drivers)
st.markdown("---")
with st.expander("Manage users, drivers & staff accounts"):
    users_df = get_all_users_df()
    st.dataframe(users_df, use_container_width=True, hide_index=True)

    u1, u2 = st.columns(2, gap="large")
    with u1:
        st.markdown("**Assign User / Driver Role**")
        non_admins = users_df[~users_df["role"].isin(["admin", "master_admin"])]
        if not non_admins.empty:
            user_map = {f"{r['name']} ({r['email']}) — {r['role']}": int(r["id"]) for _, r in non_admins.iterrows()}
            chosen = st.selectbox("Select account", list(user_map.keys()))
            new_role = st.selectbox("New role", ["user", "driver"])
            if st.button("Update role", type="primary"):
                actor = get_current_user()
                if actor is None or actor["role"] not in ("admin", "master_admin"):
                    st.error("Admin access required.")
                else:
                    try:
                        set_user_role(user_map[chosen], new_role, actor_id=actor["id"])
                        st.success("Role updated.")
                        st.rerun()
                    except (ValueError, PermissionError) as exc:
                        st.error(str(exc))

    with u2:
        if is_master_admin(admin):
            st.markdown("**Create New Admin Account (Master Admin Only)**")
            with st.form("create_admin_form", clear_on_submit=True):
                a_name = st.text_input("Staff name")
                a_email = st.text_input("Staff email")
                a_pw = st.text_input("Initial password", type="password")
                if st.form_submit_button("Create Admin Account", type="primary"):
                    actor = get_current_user()
                    if not is_master_admin(actor):
                        st.error("Only master_admin can create admin accounts.")
                    elif not a_name.strip() or not a_email.strip() or len(a_pw) < 6:
                        st.error("Name, email, and a password of at least 6 characters are required.")
                    else:
                        try:
                            create_user(a_name, a_email, a_pw, role="admin", actor_id=actor["id"])
                            st.success(f"Admin account created for {a_email}.")
                            st.rerun()
                        except (ValueError, PermissionError) as exc:
                            st.error(str(exc))

render_disclaimer()
