"""Page 2: Buy Medicine — Approved Listings Only."""

from __future__ import annotations

import streamlit as st

from utils.db import get_approved_medicines_df, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar, status_pill

st.set_page_config(page_title="Buy medicine | Medicine Waste Reduction", page_icon="assets/logo_mark.png", layout="wide")
init_db()
apply_v2_theme()
render_topbar()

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
    '[class*="st-key-buy_title_btn_"] .stButton { justify-content:flex-start !important; }'
    '[class*="st-key-buy_title_btn_"] button, '
    '[class*="st-key-buy_title_btn_"] button[data-testid="stBaseButton-tertiary"], '
    '[class*="st-key-buy_title_btn_"] button[data-testid="stBaseButton-secondary"], '
    '[class*="st-key-buy_title_btn_"] button:hover, '
    '[class*="st-key-buy_title_btn_"] button:focus { '
    'background:transparent !important; border:none !important; padding:0 !important; '
    'min-height:auto !important; height:auto !important; width:auto !important; '
    'justify-content:flex-start !important; box-shadow:none !important; text-align:left !important; }'
    '[class*="st-key-buy_title_btn_"] button * { '
    'font-size:calc(1.22rem + 2px) !important; font-weight:700 !important; color:#000000 !important; '
    'letter-spacing:-0.02em !important; line-height:1.2 !important; margin:0 !important; padding:0 !important; '
    'white-space:nowrap !important; }'
    '[class*="st-key-buy_title_btn_"] button:hover * { color:#346EAA !important; text-decoration:underline !important; }'
    '.buy-med-title-wrap { display:flex; align-items:center; gap:8px; min-width:0; }'
    '.buy-med-name { font-size:calc(1.22rem + 2px); font-weight:700; color:#000000; letter-spacing:-0.02em; '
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
    "An admin has checked and approved every listing below. "
    "After you order, a driver photographs the pack at pickup for a second admin check before delivery."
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

if shown.empty:
    st.caption("Showing 0 approved medicine(s).")
    st.info("No approved medicines match your search right now.")
else:
    grouped_meds: list[dict] = []
    for _, grp in shown.groupby(shown["medicine_name"].str.strip().str.lower(), sort=False):
        display_name = str(grp.iloc[0]["medicine_name"]).strip()
        strengths = list(dict.fromkeys(str(s).strip() for s in grp["strength"].dropna() if str(s).strip()))
        cities_list = list(dict.fromkeys(str(c).strip() for c in grp["city_area"].dropna() if str(c).strip()))
        expiries = list(dict.fromkeys(str(e).strip() for e in grp["expiry_date"].dropna() if str(e).strip()))
        grouped_meds.append(
            {
                "name": display_name,
                "strength_label": ", ".join(strengths[:2]) + (" +" if len(strengths) > 2 else ""),
                "total_packs": int(grp["quantity"].sum()),
                "seller_count": int(len(grp)),
                "cities_label": ", ".join(cities_list[:3]) + (" +" if len(cities_list) > 3 else ""),
                "expiry_label": expiries[0] if len(expiries) == 1 else f"{len(expiries)} dates",
                "first_id": int(grp.iloc[0]["id"]),
            }
        )

    st.caption(f"Showing {len(grouped_meds)} approved medicine(s) ({len(shown)} total listing(s)).")

    cols = st.columns(2, gap="medium")
    for idx, item in enumerate(grouped_meds):
        with cols[idx % 2]:
            card_key = f"{item['first_id']}_{idx}"
            open_detail = False

            with st.container(key=f"buy_card_{card_key}"):
                head_left, head_right = st.columns([1.85, 1.0], gap="small", vertical_alignment="center")
                with head_left:
                    t_col, s_col = st.columns([1.4, 0.75], gap="small", vertical_alignment="center")
                    with t_col:
                        if st.button(
                            item["name"],
                            key=f"buy_title_btn_{card_key}",
                            type="tertiary",
                        ):
                            open_detail = True
                    with s_col:
                        st.markdown(
                            f'<span class="buy-med-strength">{item["strength_label"]}</span>',
                            unsafe_allow_html=True,
                        )
                with head_right:
                    btn_text = "View sellers" if item["seller_count"] > 1 else "View listing"
                    if st.button(btn_text, key=f"buy_open_{card_key}", type="primary"):
                        open_detail = True

                seller_word = "listing" if item["seller_count"] == 1 else "listings"
                st.markdown(
                    f'<div class="buy-med-details">'
                    f'<div>'
                    f'<p style="margin:0 0 4px; font-size:0.94rem; color:#000000;">'
                    f'<strong>Available:</strong> {item["total_packs"]} pack(s) across {item["seller_count"]} {seller_word} &nbsp;·&nbsp; '
                    f'<strong>Expiry:</strong> {item["expiry_label"]}'
                    f'</p>'
                    f'<p style="margin:0; font-size:0.9rem; color:#4A4A52;">'
                    f'<strong>City:</strong> {item["cities_label"]} &nbsp;·&nbsp; '
                    f'<strong>Admin verified</strong>'
                    f'</p>'
                    f'</div>'
                    f'<div class="buy-med-details-pill">{status_pill("Approved")}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

            if open_detail:
                st.session_state["selected_medicine_name"] = item["name"]
                st.session_state["selected_medicine_id"] = item["first_id"]
                st.query_params["name"] = item["name"]
                st.switch_page("pages/7_Medicine_Detail.py")

render_disclaimer()
