"""Page 4: Medicine Availability Dashboard — Polished v2 UI (Approved Unsold Listings Only)."""

from __future__ import annotations

import html

import plotly.express as px
import streamlit as st

from utils.db import get_approved_medicines_df, get_dashboard_metrics, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(page_title="Dashboard | Medicine Waste Reduction", page_icon="📊", layout="wide")
init_db()
apply_v2_theme()
render_topbar()

st.markdown(
    '<style>'
    '@keyframes dashPulse { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.45; transform: scale(1.35); } }'
    '.dash-hero { position: relative; overflow: hidden; '
    'background: linear-gradient(135deg, #000000 0%, #0F233C 58%, #346EAA 100%); '
    'border-radius: 24px; padding: 32px 36px; margin: 1.4rem 0 1.4rem; '
    'display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 20px; '
    'box-shadow: 0 14px 36px rgba(0,0,0,0.16) !important; }'
    '.dash-hero::after { content: ""; position: absolute; right: -60px; top: -60px; width: 240px; height: 240px; '
    'border-radius: 50%; background: radial-gradient(circle, rgba(150,181,216,0.38) 0%, rgba(150,181,216,0) 70%); pointer-events: none; }'
    '.dash-hero-eyebrow { display: inline-flex; align-items: center; gap: 8px; '
    'background: rgba(150,181,216,0.18); border: 1px solid rgba(150,181,216,0.45); '
    'color: #FFFFFF; font-size: 0.74rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; '
    'padding: 5px 12px; border-radius: 999px; margin-bottom: 12px; }'
    '.dash-live-dot { width: 8px; height: 8px; border-radius: 50%; background: #96B5D8; '
    'display: inline-block; animation: dashPulse 1.8s ease-in-out infinite; }'
    '.dash-hero h1 { font-family: "Inter", sans-serif !important; margin: 0 0 8px !important; '
    'font-size: 2.2rem !important; font-weight: 800 !important; letter-spacing: -0.03em !important; '
    'color: #FFFFFF !important; line-height: 1.15 !important; }'
    '.dash-hero p { margin: 0; color: rgba(255,255,255,0.82); font-size: 0.98rem; line-height: 1.5; max-width: 540px; }'
    '.dash-hero-stat { position: relative; z-index: 1; background: rgba(255,255,255,0.10); '
    'border: 1px solid rgba(255,255,255,0.20); border-radius: 18px; padding: 16px 22px; '
    'text-align: right; min-width: 170px; backdrop-filter: blur(6px); }'
    '.dash-hero-stat-num { font-size: 2.1rem; font-weight: 800; color: #FFFFFF; line-height: 1; letter-spacing: -0.03em; }'
    '.dash-hero-stat-lbl { font-size: 0.78rem; font-weight: 600; color: #96B5D8; text-transform: uppercase; '
    'letter-spacing: 0.06em; margin-top: 6px; }'
    '.dash-kpi-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-bottom: 1.4rem; }'
    '.dash-kpi { position: relative; overflow: hidden; background: #FFFFFF; border: 1px solid rgba(0,0,0,0.08); '
    'border-radius: 22px; padding: 24px 26px; display: flex; flex-direction: column; justify-content: space-between; '
    'min-height: 168px; box-shadow: 0 6px 20px rgba(0,0,0,0.05) !important; '
    'transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease; }'
    '.dash-kpi:hover { transform: translateY(-4px); border-color: #346EAA; '
    'box-shadow: 0 14px 30px rgba(52,110,170,0.16) !important; }'
    '.dash-kpi.featured { background: linear-gradient(145deg, #346EAA 0%, #245282 100%); '
    'border-color: transparent; color: #FFFFFF; box-shadow: 0 10px 28px rgba(52,110,170,0.28) !important; }'
    '.dash-kpi.featured:hover { box-shadow: 0 16px 36px rgba(52,110,170,0.38) !important; }'
    '.dash-kpi-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 12px; }'
    '.dash-kpi-icon { width: 38px; height: 38px; border-radius: 12px; display: inline-flex; '
    'align-items: center; justify-content: center; flex-shrink: 0; }'
    '.dash-kpi-icon.on-blue { background: rgba(255,255,255,0.18); color: #FFFFFF; }'
    '.dash-kpi-icon.sky { background: rgba(150,181,216,0.28); color: #346EAA; }'
    '.dash-kpi-icon.ink { background: rgba(0,0,0,0.08); color: #000000; }'
    '.dash-kpi-label { font-size: 0.92rem; font-weight: 600; color: #4A4A52; }'
    '.dash-kpi.featured .dash-kpi-label { color: rgba(255,255,255,0.88); }'
    '.dash-kpi-val { font-size: 2.65rem; font-weight: 800; color: #000000; line-height: 1.05; letter-spacing: -0.035em; margin: 4px 0 8px; }'
    '.dash-kpi.featured .dash-kpi-val { color: #FFFFFF; }'
    '.dash-kpi-sub { font-size: 0.86rem; font-weight: 500; color: #4A4A52; }'
    '.dash-kpi.featured .dash-kpi-sub { color: rgba(255,255,255,0.82); }'
    '.dash-kpi-bar { height: 5px; width: 100%; border-radius: 999px; background: rgba(0,0,0,0.07); margin-top: 14px; overflow: hidden; }'
    '.dash-kpi.featured .dash-kpi-bar { background: rgba(255,255,255,0.22); }'
    '.dash-kpi-bar-fill { height: 100%; border-radius: 999px; }'
    '.dash-section-head { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }'
    '.dash-section-title { font-size: 1.18rem; font-weight: 800; color: #000000; letter-spacing: -0.02em; margin-bottom: 2px; }'
    '.dash-section-sub { font-size: 0.85rem; color: #4A4A52; }'
    '.dash-count-badge { background: rgba(150,181,216,0.26); color: #346EAA; font-size: 0.78rem; font-weight: 700; '
    'padding: 5px 12px; border-radius: 999px; border: 1px solid rgba(52,110,170,0.22); }'
    '.st-key-dash_filter_card, .st-key-dash_chart_name, .st-key-dash_chart_city, .st-key-dash_table_card { '
    'background: #FFFFFF !important; border: 1px solid rgba(0,0,0,0.08) !important; '
    'border-radius: 22px !important; padding: 24px 28px !important; '
    'box-shadow: 0 6px 20px rgba(0,0,0,0.05) !important; margin-bottom: 18px !important; }'
    '.st-key-dash_filter_card { border-left: 5px solid #346EAA !important; }'
    '.st-key-dash_filter_card .stSelectbox label p { font-size: 0.86rem !important; font-weight: 700 !important; color: #000000 !important; }'
    '.st-key-dash_filter_card .stSelectbox [data-baseweb="select"] > div { border-radius: 12px !important; border: 1px solid rgba(0,0,0,0.14) !important; }'
    '.st-key-dash_table_card [data-testid="stDataFrame"] { border-radius: 12px !important; overflow: hidden !important; }'
    '.dash-table-wrap { width: 100%; overflow-x: auto; border: 1px solid rgba(0,0,0,0.08); border-radius: 14px; background: #FFFFFF; }'
    '.dash-table { width: 100%; border-collapse: collapse; font-size: 0.92rem; text-align: left; }'
    '.dash-table thead th { background: #F4F6FA; color: #4A4A52; font-size: 0.76rem; font-weight: 700; '
    'text-transform: uppercase; letter-spacing: 0.06em; padding: 13px 18px; border-bottom: 1px solid rgba(0,0,0,0.08); white-space: nowrap; }'
    '.dash-table tbody td { padding: 15px 18px; border-bottom: 1px solid rgba(0,0,0,0.06); color: #000000; vertical-align: middle; }'
    '.dash-table tbody tr:last-child td { border-bottom: none; }'
    '.dash-table tbody tr:hover { background: rgba(150,181,216,0.12); }'
    '.dash-med-name { font-weight: 700; color: #000000; }'
    '.dash-strength { color: #4A4A52; font-weight: 500; }'
    '.dash-pack-chip { display: inline-flex; align-items: center; justify-content: center; '
    'background: rgba(150,181,216,0.24); color: #346EAA; font-weight: 700; font-size: 0.82rem; '
    'padding: 4px 11px; border-radius: 999px; white-space: nowrap; }'
    '.dash-status-chip { display: inline-flex; align-items: center; gap: 6px; '
    'background: #346EAA; color: #FFFFFF; font-weight: 700; font-size: 0.76rem; '
    'letter-spacing: 0.04em; text-transform: uppercase; padding: 5px 12px; border-radius: 999px; white-space: nowrap; }'
    '.dash-status-dot { width: 6px; height: 6px; border-radius: 50%; background: #FFFFFF; display: inline-block; }'
    '@media (max-width: 780px) { .dash-kpi-grid { grid-template-columns: 1fr; } .dash-hero-stat { width: 100%; text-align: left; } }'
    '</style>',
    unsafe_allow_html=True,
)

metrics = get_dashboard_metrics()
df = get_approved_medicines_df()
city_count = int(df["city_area"].dropna().nunique()) if not df.empty else 0

# Bold dark hero banner
st.markdown(
    f'<div class="dash-hero">'
    f'<div style="position:relative; z-index:1;">'
    f'<div class="dash-hero-eyebrow"><span class="dash-live-dot"></span>Live Admin-Verified Inventory</div>'
    f'<h1>Medicine availability dashboard</h1>'
    f'<p>Real-time view of sealed, admin-approved medicines ready for pickup across participating cities.</p>'
    f'</div>'
    f'<div class="dash-hero-stat">'
    f'<div class="dash-hero-stat-num">{metrics["approved_units"]} packs</div>'
    f'<div class="dash-hero-stat-lbl">Across {city_count} active cities</div>'
    f'</div>'
    f'</div>',
    unsafe_allow_html=True,
)

ICON_PACK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>'
ICON_CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>'
ICON_CLOCK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>'

# Visual KPI cards with featured primary card + icons + progress bars
st.markdown(
    f'<div class="dash-kpi-grid">'
    f'<div class="dash-kpi featured">'
    f'<div class="dash-kpi-top"><span class="dash-kpi-icon on-blue">{ICON_PACK}</span><span class="v2-pill" style="margin:0; background:rgba(255,255,255,0.18); color:#FFFFFF; border-color:rgba(255,255,255,0.35);">Live</span></div>'
    f'<div class="dash-kpi-label">Approved medicines available</div>'
    f'<div class="dash-kpi-val">{metrics["approved_listings"]}</div>'
    f'<div class="dash-kpi-sub">{metrics["approved_units"]} total sealed packs ready</div>'
    f'<div class="dash-kpi-bar"><div class="dash-kpi-bar-fill" style="width:78%; background:#FFFFFF;"></div></div></div>'
    f'<div class="dash-kpi">'
    f'<div class="dash-kpi-top"><span class="dash-kpi-icon sky">{ICON_CHECK}</span><span class="v2-pill" style="margin:0;">Verified</span></div>'
    f'<div class="dash-kpi-label">Deliveries completed</div>'
    f'<div class="dash-kpi-val">{metrics["deliveries_completed"]}</div>'
    f'<div class="dash-kpi-sub">Double-checked by admin &amp; driver</div>'
    f'<div class="dash-kpi-bar"><div class="dash-kpi-bar-fill" style="width:45%; background:#96B5D8;"></div></div></div>'
    f'<div class="dash-kpi">'
    f'<div class="dash-kpi-top"><span class="dash-kpi-icon ink">{ICON_CLOCK}</span><span class="v2-pill" style="margin:0;">Queue</span></div>'
    f'<div class="dash-kpi-label">Waiting for admin review</div>'
    f'<div class="dash-kpi-val">{metrics["pending_reviews"]}</div>'
    f'<div class="dash-kpi-sub">Donations &amp; pickup checks pending</div>'
    f'<div class="dash-kpi-bar"><div class="dash-kpi-bar-fill" style="width:62%; background:#000000;"></div></div></div>'
    f'</div>',
    unsafe_allow_html=True,
)

if df.empty:
    st.info("No approved, unsold medicines are currently available.")
    render_disclaimer()
    st.stop()

# Filter controls
with st.container(border=True, key="dash_filter_card"):
    f1, f2 = st.columns(2, gap="medium")
    with f1:
        cities = ["All cities"] + sorted(df["city_area"].dropna().unique().tolist())
        sel_city = st.selectbox("Filter by city or area", cities)
    with f2:
        names = ["All medicines"] + sorted(df["medicine_name"].dropna().unique().tolist())
        sel_name = st.selectbox("Filter by medicine name", names)

filtered = df.copy()
if sel_city != "All cities":
    filtered = filtered[filtered["city_area"] == sel_city]
if sel_name != "All medicines":
    filtered = filtered[filtered["medicine_name"] == sel_name]

if filtered.empty:
    st.warning("No approved listings match those filters.")
else:
    c1, c2 = st.columns([1.2, 1.0], gap="medium")

    with c1:
        with st.container(border=True, key="dash_chart_name"):
            total_filtered_packs = int(filtered["quantity"].sum())
            st.markdown(
                f"<div class='dash-section-head'>"
                f"<div><div class='dash-section-title'>Approved packs by medicine</div>"
                f"<div class='dash-section-sub'>Sealed packs currently listed</div></div>"
                f"<span class='dash-count-badge'>{total_filtered_packs} packs</span>"
                f"</div>",
                unsafe_allow_html=True,
            )
            by_name = filtered.groupby("medicine_name", as_index=False)["quantity"].sum().sort_values("quantity", ascending=True)
            max_name = int(by_name["quantity"].max()) if not by_name.empty else 1
            blue_shades = ["#96B5D8", "#7BA2CD", "#608FC2", "#477CB6", "#346EAA"]
            bar_colors = [blue_shades[i % len(blue_shades)] for i in range(len(by_name))]
            fig_name = px.bar(
                by_name,
                x="quantity",
                y="medicine_name",
                orientation="h",
                text="quantity",
                labels={"quantity": "Packs", "medicine_name": ""},
            )
            fig_name.update_traces(
                marker_color=bar_colors,
                marker_cornerradius=10,
                textposition="outside",
                textfont=dict(color="#000000", size=13, family="Inter, sans-serif", weight="bold"),
                hovertemplate="<b>%{y}</b><br>%{x} pack(s)<extra></extra>",
            )
            fig_name.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#000000", family="Inter, sans-serif", size=13),
                margin=dict(l=4, r=36, t=6, b=8),
                height=320,
                bargap=0.34,
                xaxis=dict(
                    showgrid=True,
                    gridcolor="rgba(0,0,0,0.06)",
                    zeroline=False,
                    title="",
                    dtick=1,
                    range=[0, max_name * 1.2],
                    tickfont=dict(color="#4A4A52", size=12),
                ),
                yaxis=dict(showgrid=False, title="", tickfont=dict(color="#000000", size=13)),
                showlegend=False,
            )
            st.plotly_chart(fig_name, use_container_width=True, config={"displayModeBar": False})

    with c2:
        with st.container(border=True, key="dash_chart_city"):
            by_city = filtered.groupby("city_area", as_index=False)["quantity"].sum().sort_values("quantity", ascending=False)
            st.markdown(
                f"<div class='dash-section-head'>"
                f"<div><div class='dash-section-title'>Distribution by city</div>"
                f"<div class='dash-section-sub'>Share of available packs</div></div>"
                f"<span class='dash-count-badge'>{len(by_city)} cities</span>"
                f"</div>",
                unsafe_allow_html=True,
            )
            fig_city = px.pie(
                by_city,
                names="city_area",
                values="quantity",
                hole=0.62,
                color_discrete_sequence=["#346EAA", "#96B5D8", "#183B63", "#5F8FC4", "#000000"],
            )
            fig_city.update_traces(
                textinfo="percent",
                textfont=dict(size=12, family="Inter, sans-serif", color="#FFFFFF", weight="bold"),
                marker=dict(line=dict(color="#FFFFFF", width=3)),
                hovertemplate="<b>%{label}</b><br>%{value} pack(s) (%{percent})<extra></extra>",
            )
            fig_city.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#000000", family="Inter, sans-serif", size=13),
                margin=dict(l=8, r=8, t=8, b=36),
                height=320,
                legend=dict(
                    orientation="h",
                    yanchor="top",
                    y=-0.04,
                    xanchor="center",
                    x=0.5,
                    font=dict(size=12, color="#000000"),
                ),
                annotations=[
                    dict(
                        text=f"<b>{total_filtered_packs}</b><br><span style='font-size:12px;color:#4A4A52'>packs</span>",
                        x=0.5,
                        y=0.5,
                        font=dict(size=24, family="Inter, sans-serif", color="#000000"),
                        showarrow=False,
                    )
                ],
            )
            st.plotly_chart(fig_city, use_container_width=True, config={"displayModeBar": False})

    with st.container(border=True, key="dash_table_card"):
        st.markdown(
            f"<div class='dash-section-head'>"
            f"<div><div class='dash-section-title'>Approved unsold listings</div>"
            f"<div class='dash-section-sub'>Every pack listed below has passed admin photo review</div></div>"
            f"<span class='dash-count-badge'>{len(filtered)} listings</span>"
            f"</div>",
            unsafe_allow_html=True,
        )
        rows_html = []
        for _, r in filtered.iterrows():
            med = html.escape(str(r["medicine_name"]))
            strength = html.escape(str(r["strength"]))
            qty = int(r["quantity"])
            qty_label = f"{qty} pack" if qty == 1 else f"{qty} packs"
            expiry = html.escape(str(r["expiry_date"]))
            city = html.escape(str(r["city_area"]))
            status = html.escape(str(r["status"]))
            rows_html.append(
                f"<tr>"
                f"<td class='dash-med-name'>{med}</td>"
                f"<td class='dash-strength'>{strength}</td>"
                f"<td><span class='dash-pack-chip'>{qty_label}</span></td>"
                f"<td style='font-variant-numeric:tabular-nums;'>{expiry}</td>"
                f"<td>{city}</td>"
                f"<td><span class='dash-status-chip'><span class='dash-status-dot'></span>{status}</span></td>"
                f"</tr>"
            )
        st.markdown(
            "<div class='dash-table-wrap'>"
            "<table class='dash-table'>"
            "<thead><tr>"
            "<th>Medicine</th><th>Strength</th><th>Packs</th>"
            "<th>Expiry Date</th><th>City / Area</th><th>Status</th>"
            "</tr></thead>"
            f"<tbody>{''.join(rows_html)}</tbody>"
            "</table></div>",
            unsafe_allow_html=True,
        )

render_disclaimer()
