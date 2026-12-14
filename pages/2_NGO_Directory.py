"""Page 2: Verified NGO Directory — Search, Filter, Map, and Organization Registration."""

from __future__ import annotations

import streamlit as st

from utils.db import (
    MEDICINE_CATEGORIES,
    create_organization,
    get_organizations_df,
    init_db,
)
from utils.ui import apply_custom_theme, render_disclaimer, render_top_navbar

st.set_page_config(page_title="NGO Directory | MedShare", page_icon="🏥", layout="wide")
init_db()
apply_custom_theme()
render_top_navbar(active="NGO Directory", dark=True)

st.title("Verified NGO & Charity Directory")
st.markdown(
    "Browse admin-verified charitable organizations, community clinics, and relief centers accepting sealed medicine donations."
)

orgs_df = get_organizations_df(verified_only=True)

# Search & Filter Controls
f1, f2, f3 = st.columns([1.2, 1, 1.1])
with f1:
    search_q = st.text_input("Search by organization name or address", placeholder="e.g., GreenBridge, Clinic...")
with f2:
    cities = ["All Cities"] + sorted(orgs_df["city"].dropna().unique().tolist()) if not orgs_df.empty else ["All Cities"]
    selected_city = st.selectbox("Filter by city / area", cities)
with f3:
    selected_cat = st.selectbox("Accepted medicine type", ["All Categories"] + MEDICINE_CATEGORIES)

filtered = orgs_df.copy()
if not filtered.empty:
    if search_q.strip():
        q = search_q.strip().lower()
        filtered = filtered[
            filtered["name"].str.lower().str.contains(q, na=False)
            | filtered["address"].str.lower().str.contains(q, na=False)
            | filtered["city"].str.lower().str.contains(q, na=False)
        ]
    if selected_city != "All Cities":
        filtered = filtered[filtered["city"] == selected_city]
    if selected_cat != "All Categories":
        filtered = filtered[filtered["accepted_categories"].str.contains(selected_cat, case=False, na=False)]

st.caption(f"Showing **{len(filtered)}** verified organization(s).")

# Map view of matching verified organizations
map_df = filtered.dropna(subset=["lat", "lon"]) if not filtered.empty else filtered
if not map_df.empty:
    with st.expander("View Verified Organizations on Map", expanded=True):
        st.map(map_df[["lat", "lon"]], zoom=3 if selected_city == "All Cities" else 11)

# Organization cards
if filtered.empty:
    st.info("No verified organizations match your current filters. Try clearing one of the filters.")
else:
    cols = st.columns(2)
    for idx, (_, row) in enumerate(filtered.iterrows()):
        with cols[idx % 2]:
            cats_html = "".join(
                f'<span class="pill pill-lavender">{c.strip()}</span>'
                for c in str(row["accepted_categories"]).split(",")
                if c.strip()
            )
            st.markdown(
                f"""
                <div class="med-card med-card-accent">
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                        <h3 style="margin:0; font-size:1.18rem; color:#00F0FF !important;">{row['name']}</h3>
                        <span class="pill pill-green">Verified ✓</span>
                    </div>
                    <p style="margin:0.45rem 0 0.25rem; color:#C7D8EC; font-size:0.93rem;">
                        <strong>Location:</strong> {row['address']}, {row['city']}
                    </p>
                    <p style="margin:0.2rem 0; color:#C7D8EC; font-size:0.93rem;">
                        <strong>Hours:</strong> {row['opening_hours']}
                    </p>
                    <p style="margin:0.2rem 0 0.65rem; color:#C7D8EC; font-size:0.93rem;">
                        <strong>Contact:</strong> {row['contact']}
                    </p>
                    <div style="margin-top:0.3rem;">{cats_html}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown("---")
with st.expander("Represent a Charity or Clinic? Apply to Join the Directory"):
    st.markdown("New organizations are reviewed and verified by an administrator before appearing publicly.")
    with st.form("register_ngo_form", clear_on_submit=True):
        o1, o2 = st.columns(2)
        with o1:
            org_name = st.text_input("Organization name *")
            org_address = st.text_input("Street address *")
            org_city = st.text_input("City / Area *")
        with o2:
            org_contact = st.text_input("Public contact (email / phone) *")
            org_hours = st.text_input("Opening hours *", value="Mon–Fri 9:00 AM – 5:00 PM")
            org_cats = st.multiselect("Accepted medicine categories *", MEDICINE_CATEGORIES)

        submit_org = st.form_submit_button("Submit Organization for Verification", type="primary")
        if submit_org:
            if not (org_name.strip() and org_address.strip() and org_city.strip() and org_contact.strip() and org_cats):
                st.error("Please fill in all required fields and select at least one accepted category.")
            else:
                new_id = create_organization(
                    name=org_name,
                    address=org_address,
                    city=org_city,
                    contact=org_contact,
                    accepted_categories=org_cats,
                    opening_hours=org_hours,
                )
                st.success(
                    f"Application #{new_id} submitted for **{org_name}**! "
                    "An administrator can now verify it in the Admin panel."
                )

render_disclaimer()
