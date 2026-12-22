"""Page 2: Buy Medicine — Approved Listings Only."""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from utils.auth import get_current_user
from utils.db import create_order, get_approved_medicines_df, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(
    page_title="Buy Medicine | Medicine Waste Reduction",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()
render_topbar()

user = get_current_user()
df = get_approved_medicines_df()

if user is None:
    st.markdown(
        """<style>
.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 1100px !important;
  padding-top: 0 !important;
  padding-bottom: 48px !important;
  padding-left: 40px !important;
  padding-right: 40px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  box-sizing: border-box !important;
}
.buy-out-header-wrap {
  margin: 32px 0 24px;
}
.buy-out-title {
  font-size: 28px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  letter-spacing: -0.01em !important;
  color: #000000 !important;
  margin: 0 0 8px !important;
}
.buy-out-subtitle {
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) {
  align-items: flex-start !important;
  margin: 32px 0 24px !important;
}
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) button[data-testid="stBaseButton-secondary"],
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) button[data-testid="baseButton-secondary"],
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) .stButton > button[kind="secondary"] {
  background: #FFFFFF !important;
  color: #346EAA !important;
  border: 1.5px solid #346EAA !important;
  border-radius: 8px !important;
  min-height: 38px !important;
  height: 38px !important;
  padding: 0 14px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  white-space: nowrap !important;
}
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) button[data-testid="stBaseButton-primary"],
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) button[data-testid="baseButton-primary"],
div[data-testid="stHorizontalBlock"]:has(.buy-out-title) .stButton > button[kind="primary"] {
  background: #346EAA !important;
  color: #FFFFFF !important;
  border: 1.5px solid #346EAA !important;
  border-radius: 8px !important;
  min-height: 38px !important;
  height: 38px !important;
  padding: 0 14px !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  white-space: nowrap !important;
}
.st-key-buy_out_toolbar {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 16px !important;
  margin-bottom: 16px !important;
  box-shadow: none !important;
}
.st-key-buy_out_toolbar .stTextInput label p,
.st-key-buy_out_toolbar .stSelectbox label p {
  font-size: 14px !important;
  font-weight: 500 !important;
  color: #2B333B !important;
  line-height: 1.35 !important;
}
.st-key-buy_out_toolbar .stTextInput [data-baseweb="input"],
.st-key-buy_out_toolbar .stSelectbox [data-baseweb="select"] > div {
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  min-height: 40px !important;
  font-size: 15px !important;
}
.buy-out-count {
  font-size: 14px !important;
  font-weight: 400 !important;
  color: #4A5560 !important;
  margin: 0 0 16px !important;
}
[class*="st-key-buy_out_card_"] {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 20px !important;
  margin-bottom: 20px !important;
  box-shadow: none !important;
  box-sizing: border-box !important;
  gap: 12px !important;
}
.buy-out-card-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
}
.buy-out-card-name {
  font-size: 16px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  line-height: 1.3 !important;
  margin: 0 !important;
}
.buy-out-card-strength {
  font-size: 14px !important;
  font-weight: 400 !important;
  color: #4A5560 !important;
  margin: 2px 0 0 !important;
}
.buy-out-status {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px !important;
  font-weight: 500 !important;
  color: #2B333B !important;
  white-space: nowrap;
  flex-shrink: 0;
}
.buy-out-status-dot {
  width: 7px;
  height: 7px;
  border-radius: 999px;
  background: #346EAA;
}
.buy-out-meta {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding-top: 10px;
  border-top: 1px solid #E3E5EA;
  font-size: 14px !important;
  color: #4A5560 !important;
  font-variant-numeric: tabular-nums;
}
.buy-out-meta strong {
  color: #2B333B !important;
  font-weight: 500 !important;
}
[class*="st-key-buy_out_card_"] button[data-testid="stBaseButton-primary"],
[class*="st-key-buy_out_card_"] button[data-testid="baseButton-primary"],
[class*="st-key-buy_out_card_"] .stButton > button[kind="primary"] {
  background: #346EAA !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 8px !important;
  height: 40px !important;
  min-height: 40px !important;
  width: 100% !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  padding: 0 14px !important;
}
[class*="st-key-buy_out_card_"] button[data-testid="stBaseButton-primary"]:hover,
[class*="st-key-buy_out_card_"] button[data-testid="baseButton-primary"]:hover,
[class*="st-key-buy_out_card_"] .stButton > button[kind="primary"]:hover {
  background: #000000 !important;
}
.buy-out-strip {
  margin-top: 12px;
  padding: 14px 20px;
  background: #FFFFFF;
  border: 1px solid #D5D7DD;
  border-radius: 8px;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}
.buy-out-strip-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px !important;
  font-weight: 400 !important;
  color: #2B333B !important;
}
.buy-out-strip-num {
  color: #346EAA !important;
  font-weight: 600 !important;
  font-size: 14px !important;
  font-variant-numeric: tabular-nums;
}
@media (max-width: 1024px) {
  div[data-testid="stHorizontalBlock"]:has([class*="st-key-buy_out_card_"]) {
    display: grid !important;
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    gap: 16px !important;
  }
}
@media (max-width: 640px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-left: 16px !important;
    padding-right: 16px !important;
  }
  div[data-testid="stHorizontalBlock"]:has([class*="st-key-buy_out_card_"]) {
    grid-template-columns: 1fr !important;
  }
  .buy-out-strip {
    grid-template-columns: 1fr;
    gap: 10px;
  }
}
</style>""",
        unsafe_allow_html=True,
    )

    # Header row: title + subtitle on left, inline Log in / Create an account on right
    h_left, h_btn1, h_btn2 = st.columns([2.6, 0.55, 0.95], gap="small")
    with h_left:
        st.markdown(
            '<div class="buy-out-title">Buy approved medicine</div>'
            '<p class="buy-out-subtitle">Every listing below has been checked and approved by an admin. '
            'After you buy, a driver photographs the pack at pickup for a second admin check before delivery.</p>',
            unsafe_allow_html=True,
        )
    with h_btn1:
        if st.button("Log in", key="buy_out_login", type="secondary", use_container_width=True):
            st.session_state["login_mode"] = "user"
            st.session_state["show_signup"] = False
            st.session_state["post_login_page"] = "pages/2_Buy.py"
            st.switch_page("pages/0_Login.py")
    with h_btn2:
        if st.button("Create an account", key="buy_out_signup", type="primary", use_container_width=True):
            st.session_state["login_mode"] = "user"
            st.session_state["show_signup"] = True
            st.session_state["post_login_page"] = "pages/2_Buy.py"
            st.switch_page("pages/0_Login.py")

    # Search and city filter toolbar
    with st.container(key="buy_out_toolbar"):
        c1, c2 = st.columns([1.4, 1.0], gap="medium")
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

    st.markdown(
        f'<p class="buy-out-count">Showing {len(shown)} admin-approved listing(s).</p>',
        unsafe_allow_html=True,
    )

    if shown.empty:
        st.info("No approved medicines match your search right now.")
    else:
        cols = st.columns(3, gap="medium")
        for idx, (_, row) in enumerate(shown.iterrows()):
            with cols[idx % 3]:
                med_id = int(row["id"])
                med_name = html.escape(str(row["medicine_name"]))
                strength = html.escape(str(row["strength"]))
                qty = int(row["quantity"])
                expiry = html.escape(str(row["expiry_date"]))
                city = html.escape(str(row["city_area"]))
                with st.container(key=f"buy_out_card_{med_id}"):
                    st.markdown(
                        f'<div class="buy-out-card-top">'
                        f'<div>'
                        f'<div class="buy-out-card-name">{med_name}</div>'
                        f'<div class="buy-out-card-strength">{strength}</div>'
                        f'</div>'
                        f'<span class="buy-out-status"><span class="buy-out-status-dot"></span>Approved</span>'
                        f'</div>'
                        f'<div class="buy-out-meta">'
                        f'<div><strong>Quantity:</strong> {qty} pack(s)</div>'
                        f'<div><strong>Expiry:</strong> {expiry}</div>'
                        f'<div><strong>City:</strong> {city}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                    if st.button("Buy medicine", key=f"buy_out_btn_{med_id}", type="primary", use_container_width=True):
                        st.session_state["login_mode"] = "user"
                        st.session_state["show_signup"] = False
                        st.session_state["login_notice"] = "Log in to buy this medicine"
                        st.session_state["post_login_page"] = "pages/2_Buy.py"
                        st.switch_page("pages/0_Login.py")

    # Slim 3-step strip at the bottom
    st.markdown(
        '<div class="buy-out-strip">'
        '<div class="buy-out-strip-item"><span class="buy-out-strip-num">1</span><span>Browse approved packs</span></div>'
        '<div class="buy-out-strip-item"><span class="buy-out-strip-num">2</span><span>Place an order</span></div>'
        '<div class="buy-out-strip-item"><span class="buy-out-strip-num">3</span><span>Pickup check before delivery</span></div>'
        '</div>',
        unsafe_allow_html=True,
    )

    render_disclaimer()
    st.stop()

# Signed-in state (unchanged)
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
                    if user["role"] != "admin":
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

            if buy_clicked:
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
