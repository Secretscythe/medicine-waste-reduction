"""Page 2: Buy Medicine — Approved Listings Only."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from utils.auth import get_current_user
from utils.db import create_order, get_approved_medicines_df, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(page_title="Buy Medicine | Medicine Waste Reduction", page_icon="🛒", layout="wide")
init_db()
apply_v2_theme()
render_topbar()

user = get_current_user()

st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)
st.markdown(
    '<div style="font-family:Inter,sans-serif; font-size:42px; font-weight:800; color:#000000; '
    'letter-spacing:-0.025em; line-height:1.15; margin:0 0 0.6rem;">Buy approved medicine</div>',
    unsafe_allow_html=True,
)
st.markdown(
    "Every listing below has been **checked and approved by an admin**. "
    "After you buy, a driver photographs the pack at pickup for a second admin check before delivery."
)

df = get_approved_medicines_df()

c1, c2 = st.columns([1.4, 1.0])
with c1:
    q = st.text_input("Search by medicine name", placeholder="e.g., Cetirizine, Vitamin D3...")
with c2:
    cities = ["All cities"] + sorted(df["city_area"].dropna().unique().tolist()) if not df.empty else ["All cities"]
    city_filter = st.selectbox("City or area", cities)

shown = df.copy()
if not shown.empty:
    if q.strip():
        shown = shown[shown["medicine_name"].str.lower().str.contains(q.strip().lower(), na=False)]
    if city_filter != "All cities":
        shown = shown[shown["city_area"] == city_filter]

st.caption(f"Showing **{len(shown)}** admin-approved listing(s).")

if shown.empty:
    st.info("No approved medicines match your search right now.")
else:
    cols = st.columns(2, gap="medium")
    for idx, (_, row) in enumerate(shown.iterrows()):
        with cols[idx % 2]:
            st.markdown(
                f'<div class="v2-card" style="border-radius:20px; padding:26px 28px; min-height:152px;">'
                f'<div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">'
                f'<strong style="font-size:1.12rem; color:#000000;">{row["medicine_name"]} {row["strength"]}</strong>'
                f'{status_pill("Approved")}'
                f'</div>'
                f'<p style="margin:0.55rem 0 0.2rem; font-size:0.94rem; color:#000000;">'
                f'<strong>Quantity:</strong> {row["quantity"]} pack(s) &nbsp;·&nbsp; '
                f'<strong>Expiry:</strong> {row["expiry_date"]}'
                f'</p>'
                f'<p style="margin:0.2rem 0 0; font-size:0.9rem; color:#4A4A52;">'
                f'<strong>City:</strong> {row["city_area"]} &nbsp;·&nbsp; '
                f'<strong>Admin verified</strong>'
                f'</p>'
                f'</div>',
                unsafe_allow_html=True,
            )
            if row["front_photo"] and Path(str(row["front_photo"])).exists():
                st.image(str(row["front_photo"]), width=220)

            med_id = int(row["id"])
            if user is None:
                st.page_link("pages/0_Login.py", label="Sign in to buy →")
            elif user["role"] == "admin":
                st.caption("Admin accounts cannot purchase listings.")
            else:
                if st.button("Buy medicine", key=f"buy_{med_id}", type="primary"):
                    try:
                        order_id = create_order(medicine_id=med_id, buyer_id=user["id"])
                        st.success(
                            f"Order #{order_id} created! A driver will now photograph the pack at pickup "
                            "for admin verification before delivery. Track it in My Orders."
                        )
                        st.rerun()
                    except ValueError as exc:
                        st.error(str(exc))

render_disclaimer()
