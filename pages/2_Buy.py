"""Page 2: Buy Medicine — Approved Listings Only."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from utils.auth import get_current_user, render_signed_out_gate
from utils.db import create_order, get_approved_medicines_df, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(page_title="Buy Medicine | Medicine Waste Reduction", page_icon="🛒", layout="wide")
init_db()
apply_v2_theme()
render_topbar()

user = get_current_user()

st.markdown(
    '<style>'
    '[class*="st-key-buy_card_"] { height:104px; overflow:hidden; '
    'background:#FFFFFF; border:1px solid rgba(0,0,0,0.12); border-radius:18px; '
    'padding:22px 26px; margin-bottom:18px; cursor:pointer; box-sizing:border-box; gap:0 !important; '
    'transition:height 0.24s ease, border-color 0.22s ease, box-shadow 0.22s ease; '
    'box-shadow:0 3px 14px rgba(0,0,0,0.04) !important; }'
    '[class*="st-key-buy_card_"]:hover, [class*="st-key-buy_card_"]:focus-within { height:174px; border-color:#346EAA; '
    'box-shadow:0 10px 28px rgba(52,110,170,0.13) !important; }'
    '[class*="st-key-buy_card_"] [data-testid="stMarkdownContainer"], '
    '[class*="st-key-buy_card_"] [data-testid="stMarkdown"], '
    '[class*="st-key-buy_card_"] [data-testid="stElementContainer"] { margin:0 !important; padding:0 !important; }'
    '[class*="st-key-buy_card_"] div[data-testid="stHorizontalBlock"] { '
    'align-items:center !important; gap:12px !important; min-height:38px; '
    'transform:translateY(11px); transition:transform 0.22s ease; }'
    '[class*="st-key-buy_card_"]:hover div[data-testid="stHorizontalBlock"], '
    '[class*="st-key-buy_card_"]:focus-within div[data-testid="stHorizontalBlock"] { transform:translateY(0); }'
    '[class*="st-key-buy_card_"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] { '
    'display:flex !important; flex-direction:column !important; justify-content:center !important; align-self:center !important; }'
    '[class*="st-key-buy_card_"] div[data-testid="stHorizontalBlock"] [data-testid="stVerticalBlock"] { gap:0 !important; }'
    '[class*="st-key-buy_card_"] .stButton { display:flex !important; justify-content:flex-end !important; align-items:center !important; margin:0 !important; }'
    '[class*="st-key-buy_card_"] button[data-testid="stBaseButton-primary"], '
    '[class*="st-key-buy_card_"] button[data-testid="baseButton-primary"], '
    '[class*="st-key-buy_card_"] .stButton > button[kind="primary"] { '
    'min-height:36px !important; height:36px !important; width:auto !important; '
    'padding:0 16px !important; border-radius:10px !important; '
    'background:#346EAA !important; border:1px solid #346EAA !important; '
    'font-size:13px !important; font-weight:600 !important; letter-spacing:-0.01em !important; '
    'white-space:nowrap !important; box-shadow:0 2px 6px rgba(52,110,170,0.22) !important; '
    'transition:background-color 0.18s ease, border-color 0.18s ease, transform 0.15s ease, box-shadow 0.18s ease !important; }'
    '[class*="st-key-buy_card_"] button[data-testid="stBaseButton-primary"]:hover, '
    '[class*="st-key-buy_card_"] button[data-testid="baseButton-primary"]:hover, '
    '[class*="st-key-buy_card_"] .stButton > button[kind="primary"]:hover { '
    'background:#000000 !important; border-color:#000000 !important; '
    'transform:translateY(-1px) !important; box-shadow:0 4px 12px rgba(0,0,0,0.18) !important; }'
    '[class*="st-key-buy_card_"] button[data-testid="stBaseButton-primary"] *, '
    '[class*="st-key-buy_card_"] button[data-testid="baseButton-primary"] *, '
    '[class*="st-key-buy_card_"] .stButton > button[kind="primary"] * { '
    'font-size:13px !important; font-weight:600 !important; line-height:1 !important; margin:0 !important; white-space:nowrap !important; }'
    '.buy-med-title-wrap { display:flex; align-items:center; gap:8px; min-width:0; }'
    '.buy-med-name { font-size:1.22rem; font-weight:700; color:#000000; letter-spacing:-0.02em; '
    'line-height:1.2; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }'
    '.buy-med-strength { font-size:0.8rem; font-weight:600; color:#4A4A52; background:#F2F4F8; '
    'border:1px solid rgba(0,0,0,0.08); padding:2px 8px; border-radius:6px; white-space:nowrap; flex-shrink:0; }'
    '.buy-med-details { display:flex; justify-content:space-between; align-items:center; gap:12px; '
    'margin-top:16px; padding-top:12px; border-top:1px solid rgba(0,0,0,0.08); '
    'opacity:0; transform:translateY(10px); '
    'transition:opacity 0.22s ease 0.08s, transform 0.22s ease 0.08s; }'
    '[class*="st-key-buy_card_"]:hover .buy-med-details, '
    '[class*="st-key-buy_card_"]:focus-within .buy-med-details { opacity:1; transform:translateY(0); }'
    '.buy-med-details-pill { flex-shrink:0; }'
    '.buy-med-details-pill .v2-pill { font-size:10.5px; padding:4px 11px; }'
    '@media (hover: none) { [class*="st-key-buy_card_"] { height:auto; min-height:174px; } '
    '[class*="st-key-buy_card_"] div[data-testid="stHorizontalBlock"] { transform:none; } '
    '.buy-med-details { opacity:1; transform:none; } }'
    '</style>',
    unsafe_allow_html=True,
)

if user is None:
    render_signed_out_gate(
        page_title="Buy approved medicine",
        subtitle="Every listing below has been checked and approved by an admin before it is shown.",
        steps_heading="How buying works",
        steps=[
            ("Browse approved packs", "Search by medicine name or filter by city below."),
            ("Sign in and place an order", "Reserve a sealed pack with your account."),
            ("Pickup check before delivery", "A driver photographs the pack for a second admin check before delivery."),
        ],
        cta_heading="Sign in to buy",
        cta_body="Create an account or log in to purchase approved medicine and track delivery.",
        cta_note="Takes about two minutes.",
        show_disclaimer=False,
        stop=False,
        key_prefix="buy",
    )
    st.markdown("<div style='height:1.2rem;'></div>", unsafe_allow_html=True)
else:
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
                head_left, head_right = st.columns([1.85, 1.0], gap="small", vertical_alignment="center")
                with head_left:
                    st.markdown(
                        f'<div class="buy-med-title-wrap">'
                        f'<span class="buy-med-name">{row["medicine_name"]}</span>'
                        f'<span class="buy-med-strength">{row["strength"]}</span>'
                        f'</div>',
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
