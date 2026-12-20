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
    '.buy-med-slot { position:relative; height:190px; margin-bottom:10px; }'
    '.buy-med-card { position:absolute; top:0; left:0; right:0; height:112px; overflow:hidden; '
    'background:#FFFFFF; border:1px solid rgba(0,0,0,0.15); border-radius:20px; '
    'padding:24px 28px; cursor:pointer; box-sizing:border-box; '
    'transition:height 0.24s ease, border-color 0.22s ease, box-shadow 0.22s ease; '
    'box-shadow:0 4px 16px rgba(0,0,0,0.05) !important; }'
    '.buy-med-card:hover, .buy-med-card:focus-within { height:184px; border-color:#346EAA; z-index:5; '
    'box-shadow:0 10px 26px rgba(52,110,170,0.14) !important; }'
    '.buy-med-head { display:flex; justify-content:space-between; align-items:center; gap:10px; height:36px; '
    'transform:translateY(14px); transition:transform 0.22s ease; }'
    '.buy-med-card:hover .buy-med-head, .buy-med-card:focus-within .buy-med-head { transform:translateY(0); }'
    '.buy-med-title { font-size:1.35rem; font-weight:800; color:#000000; letter-spacing:-0.02em; }'
    '.buy-med-details { margin-top:18px; padding-top:14px; border-top:1px solid rgba(0,0,0,0.1); '
    'opacity:0; transform:translateY(12px); '
    'transition:opacity 0.22s ease 0.08s, transform 0.22s ease 0.08s; }'
    '.buy-med-card:hover .buy-med-details, .buy-med-card:focus-within .buy-med-details { opacity:1; transform:translateY(0); }'
    '@media (hover: none) { .buy-med-card { height:184px; } .buy-med-head { transform:none; } .buy-med-details { opacity:1; transform:none; } }'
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
                f'<div class="buy-med-slot">'
                f'<div class="buy-med-card" tabindex="0">'
                f'<div class="buy-med-head">'
                f'<span class="buy-med-title">{row["medicine_name"]} {row["strength"]}</span>'
                f'{status_pill("Approved")}'
                f'</div>'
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
                f'</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            if row["front_photo"] and Path(str(row["front_photo"])).exists():
                st.image(str(row["front_photo"]), width=220)

            med_id = int(row["id"])
            if user is not None and user["role"] != "admin":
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
