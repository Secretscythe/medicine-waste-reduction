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
    '[class*="st-key-buy_card_"] { height:112px; overflow:hidden; '
    'background:#FFFFFF; border:1px solid rgba(0,0,0,0.15); border-radius:20px; '
    'padding:24px 28px; margin-bottom:18px; cursor:pointer; box-sizing:border-box; gap:0 !important; '
    'transition:height 0.24s ease, border-color 0.22s ease, box-shadow 0.22s ease; '
    'box-shadow:0 4px 16px rgba(0,0,0,0.05) !important; }'
    '[class*="st-key-buy_card_"]:hover, [class*="st-key-buy_card_"]:focus-within { height:176px; border-color:#346EAA; '
    'box-shadow:0 10px 26px rgba(52,110,170,0.14) !important; }'
    '[class*="st-key-buy_card_"] div[data-testid="stHorizontalBlock"] { '
    'align-items:center !important; gap:10px !important; min-height:36px; '
    'transform:translateY(14px); transition:transform 0.22s ease; }'
    '[class*="st-key-buy_card_"]:hover div[data-testid="stHorizontalBlock"], '
    '[class*="st-key-buy_card_"]:focus-within div[data-testid="stHorizontalBlock"] { transform:translateY(0); }'
    '[class*="st-key-buy_card_"] div[data-testid="stColumn"] { justify-content:center !important; }'
    '[class*="st-key-buy_card_"] .stButton { display:flex; justify-content:flex-end; }'
    '[class*="st-key-buy_card_"] button[data-testid="stBaseButton-primary"], '
    '[class*="st-key-buy_card_"] button[data-testid="baseButton-primary"], '
    '[class*="st-key-buy_card_"] .stButton > button[kind="primary"] { '
    'min-height:36px !important; height:36px !important; width:auto !important; '
    'padding:0 18px !important; border-radius:999px !important; '
    'font-size:13px !important; font-weight:700 !important; white-space:nowrap !important; }'
    '[class*="st-key-buy_card_"] button[data-testid="stBaseButton-primary"] *, '
    '[class*="st-key-buy_card_"] button[data-testid="baseButton-primary"] *, '
    '[class*="st-key-buy_card_"] .stButton > button[kind="primary"] * { '
    'font-size:13px !important; white-space:nowrap !important; }'
    '.buy-med-title { font-size:1.35rem; font-weight:800; color:#000000; letter-spacing:-0.02em; '
    'line-height:1.2; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }'
    '.buy-med-details { display:flex; justify-content:space-between; align-items:center; gap:12px; '
    'margin-top:16px; padding-top:12px; border-top:1px solid rgba(0,0,0,0.1); '
    'opacity:0; transform:translateY(10px); '
    'transition:opacity 0.22s ease 0.08s, transform 0.22s ease 0.08s; }'
    '[class*="st-key-buy_card_"]:hover .buy-med-details, '
    '[class*="st-key-buy_card_"]:focus-within .buy-med-details { opacity:1; transform:translateY(0); }'
    '.buy-med-details-pill { flex-shrink:0; }'
    '@media (hover: none) { [class*="st-key-buy_card_"] { height:auto; min-height:176px; } '
    '[class*="st-key-buy_card_"] div[data-testid="stHorizontalBlock"] { transform:none; } '
    '.buy-med-details { opacity:1; transform:none; } }'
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
            med_id = int(row["id"])
            buy_clicked = False

            with st.container(key=f"buy_card_{med_id}"):
                head_left, head_right = st.columns([1.75, 1.0], gap="small", vertical_alignment="center")
                with head_left:
                    st.markdown(
                        f'<div class="buy-med-title">{row["medicine_name"]} {row["strength"]}</div>',
                        unsafe_allow_html=True,
                    )
                with head_right:
                    if user is not None and user["role"] != "admin":
                        buy_clicked = st.button("Buy medicine", key=f"buy_{med_id}", type="primary")

                st.markdown(
                    f'<div class="buy-med-details">'
                    f'<div>'
                    f'<p style="margin:0 0 4px; font-size:0.94rem; color:#000000;">'
                    f'<strong>Quantity:</strong> {row["quantity"]} pack(s) &nbsp;·&nbsp; '
                    f'<strong>Expiry:</strong> {row["expiry_date"]}'
                    f'</p>'
                    f'<p style="margin:0; font-size:0.9rem; color:#4A4A52;">'
                    f'<strong>City:</strong> {row["city_area"]} &nbsp;·&nbsp; '
                    f'<strong>Admin verified</strong>'
                    f'</p>'
                    f'</div>'
                    f'<div class="buy-med-details-pill">{status_pill("Approved")}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

            if buy_clicked and user is not None:
                try:
                    order_id = create_order(medicine_id=med_id, buyer_id=user["id"])
                    st.success(
                        f"Order #{order_id} created! A driver will now photograph the pack at pickup "
                        "for admin verification before delivery. Track it in My Orders."
                    )
                    st.rerun()
                except ValueError as exc:
                    st.error(str(exc))

            if row["front_photo"] and Path(str(row["front_photo"])).exists():
                st.image(str(row["front_photo"]), width=220)

render_disclaimer()
