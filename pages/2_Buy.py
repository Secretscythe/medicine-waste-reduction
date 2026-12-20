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

st.markdown(
    '<style>'
    '.buy-med-card { background:#FFFFFF; border:1px solid rgba(0,0,0,0.15); border-radius:20px; '
    'padding:26px 28px; margin-bottom:14px; min-height:140px; display:flex; flex-direction:column; '
    'justify-content:center; cursor:pointer; transition:border-color 0.22s ease, transform 0.22s ease, box-shadow 0.22s ease; '
    'box-shadow:0 4px 16px rgba(0,0,0,0.05) !important; }'
    '.buy-med-card:hover, .buy-med-card:focus-within { border-color:#346EAA; transform:translateY(-2px); '
    'box-shadow:0 8px 24px rgba(52,110,170,0.14) !important; }'
    '.buy-med-head { display:flex; justify-content:space-between; align-items:center; gap:10px; }'
    '.buy-med-title { font-size:1.35rem; font-weight:800; color:#000000; letter-spacing:-0.02em; }'
    '.buy-med-hint { font-size:0.84rem; color:#4A4A52; margin-top:8px; transition:opacity 0.18s ease, max-height 0.2s ease; max-height:24px; opacity:0.85; }'
    '.buy-med-card:hover .buy-med-hint, .buy-med-card:focus-within .buy-med-hint { opacity:0; max-height:0; margin-top:0; overflow:hidden; }'
    '.buy-med-details { max-height:0; opacity:0; overflow:hidden; transform:translateY(6px); '
    'transition:max-height 0.28s ease, opacity 0.24s ease, transform 0.24s ease, margin-top 0.24s ease; margin-top:0; }'
    '.buy-med-card:hover .buy-med-details, .buy-med-card:focus-within .buy-med-details { max-height:140px; opacity:1; transform:translateY(0); margin-top:14px; padding-top:12px; border-top:1px solid rgba(0,0,0,0.1); }'
    '@media (hover: none) { .buy-med-hint { display:none; } .buy-med-details { max-height:140px; opacity:1; transform:none; margin-top:12px; padding-top:10px; border-top:1px solid rgba(0,0,0,0.1); } }'
    '</style>',
    unsafe_allow_html=True,
)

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
                f'<div class="buy-med-card" tabindex="0">'
                f'<div class="buy-med-head">'
                f'<span class="buy-med-title">{row["medicine_name"]} {row["strength"]}</span>'
                f'{status_pill("Approved")}'
                f'</div>'
                f'<div class="buy-med-hint">Hover to view expiry date, quantity &amp; city</div>'
                f'<div class="buy-med-details">'
                f'<p style="margin:0 0 4px; font-size:0.94rem; color:#000000;">'
                f'<strong>Quantity:</strong> {row["quantity"]} pack(s) &nbsp;·&nbsp; '
                f'<strong>Expiry:</strong> {row["expiry_date"]}'
                f'</p>'
                f'<p style="margin:0; font-size:0.9rem; color:#4A4A52;">'
                f'<strong>City:</strong> {row["city_area"]} &nbsp;·&nbsp; '
                f'<strong>Admin verified</strong>'
                f'</p>'
                f'</div>'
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
