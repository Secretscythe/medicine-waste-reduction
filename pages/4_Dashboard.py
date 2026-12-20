"""Page 4: Medicine Availability Dashboard — Polished v2 UI (Approved Unsold Listings Only)."""

from __future__ import annotations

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
    '.dash-hero { background: #FFFFFF; border: 1px solid rgba(0,0,0,0.08); border-radius: 20px; '
    'padding: 26px 30px; margin: 1.5rem 0 1.25rem; display: flex; justify-content: space-between; '
    'align-items: center; flex-wrap: wrap; gap: 14px; '
    'box-shadow: 0 4px 18px rgba(0,0,0,0.04) !important; }'
    '.dash-hero h1 { font-family: "Inter", sans-serif !important; margin: 0 0 6px !important; '
    'font-size: 1.85rem !important; font-weight: 800 !important; letter-spacing: -0.025em !important; '
    'color: #000000 !important; line-height: 1.2 !important; }'
    '.dash-hero p { margin: 0; color: #4A4A52; font-size: 0.96rem; line-height: 1.5; }'
    '.dash-kpi-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-bottom: 1.35rem; }'
    '.dash-kpi { background: #FFFFFF; border: 1px solid rgba(0,0,0,0.08); border-radius: 20px; '
    'padding: 22px 24px; display: flex; flex-direction: column; justify-content: space-between; '
    'min-height: 144px; box-shadow: 0 4px 18px rgba(0,0,0,0.04) !important; '
    'transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease; }'
    '.dash-kpi:hover { transform: translateY(-2px); border-color: rgba(52,110,170,0.35); '
    'box-shadow: 0 10px 26px rgba(52,110,170,0.10) !important; }'
    '.dash-kpi-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-bottom: 10px; }'
    '.dash-kpi-label { font-size: 0.95rem; font-weight: 600; color: #4A4A52; }'
    '.dash-kpi-val { font-size: 2.35rem; font-weight: 800; color: #346EAA; line-height: 1.05; letter-spacing: -0.03em; margin: 2px 0 8px; }'
    '.dash-kpi-sub { font-size: 0.88rem; font-weight: 500; color: #4A4A52; }'
    '.dash-section-title { font-size: 1.18rem; font-weight: 700; color: #000000; letter-spacing: -0.015em; margin-bottom: 4px; }'
    '.dash-section-sub { font-size: 0.86rem; color: #4A4A52; margin-bottom: 14px; }'
    '.st-key-dash_filter_card, .st-key-dash_chart_name, .st-key-dash_chart_city, .st-key-dash_table_card { '
    'background: #FFFFFF !important; border: 1px solid rgba(0,0,0,0.08) !important; '
    'border-radius: 20px !important; padding: 24px 28px !important; '
    'box-shadow: 0 4px 18px rgba(0,0,0,0.04) !important; margin-bottom: 18px !important; }'
    '.st-key-dash_filter_card .stSelectbox label p { font-size: 0.88rem !important; font-weight: 600 !important; color: #4A4A52 !important; }'
    '.st-key-dash_filter_card .stSelectbox [data-baseweb="select"] > div { border-radius: 12px !important; border: 1px solid rgba(0,0,0,0.14) !important; }'
    '.st-key-dash_table_card [data-testid="stDataFrame"] { border-radius: 12px !important; overflow: hidden !important; }'
    '@media (max-width: 780px) { .dash-kpi-grid { grid-template-columns: 1fr; } }'
    '</style>',
    unsafe_allow_html=True,
)

metrics = get_dashboard_metrics()

# Clean hero header
st.markdown(
    '<div class="dash-hero">'
    '<div>'
    '<h1>Medicine availability dashboard</h1>'
    '<p>Live overview of <strong>admin-approved, unsold</strong> medicines available by name and by city.</p>'
    '</div>'
    '<div><span class="v2-pill pill-green" style="margin:0;">Admin-verified inventory</span></div>'
    '</div>',
    unsafe_allow_html=True,
)

# Equal-height KPI cards
st.markdown(
    f'<div class="dash-kpi-grid">'
    f'<div class="dash-kpi">'
    f'<div class="dash-kpi-top"><span class="dash-kpi-label">Approved medicines available</span><span class="v2-pill pill-green" style="margin:0;">Live</span></div>'
    f'<div class="dash-kpi-val">{metrics["approved_listings"]}</div>'
    f'<div class="dash-kpi-sub">{metrics["approved_units"]} total sealed packs ready</div></div>'
    f'<div class="dash-kpi">'
    f'<div class="dash-kpi-top"><span class="dash-kpi-label">Deliveries completed</span><span class="v2-pill" style="margin:0;">Verified</span></div>'
    f'<div class="dash-kpi-val">{metrics["deliveries_completed"]}</div>'
    f'<div class="dash-kpi-sub">Double-checked by admin &amp; driver</div></div>'
    f'<div class="dash-kpi">'
    f'<div class="dash-kpi-top"><span class="dash-kpi-label">Waiting for admin review</span><span class="v2-pill" style="margin:0;">Queue</span></div>'
    f'<div class="dash-kpi-val">{metrics["pending_reviews"]}</div>'
    f'<div class="dash-kpi-sub">Donations &amp; pickup checks pending</div></div>'
    f'</div>',
    unsafe_allow_html=True,
)

df = get_approved_medicines_df()
if df.empty:
    st.info("No approved, unsold medicines are currently available.")
    render_disclaimer()
    st.stop()

# Filter controls
with st.container(border=True, key="dash_filter_card"):
    st.markdown(
        "<div class='dash-section-title'>Filter availability</div>"
        "<div class='dash-section-sub'>Narrow down charts and listings by city or medicine name</div>",
        unsafe_allow_html=True,
    )
    f1, f2 = st.columns(2, gap="medium")
    with f1:
        cities = ["All cities"] + sorted(df["city_area"].dropna().unique().tolist())
        sel_city = st.selectbox("City or area", cities)
    with f2:
        names = ["All medicines"] + sorted(df["medicine_name"].dropna().unique().tolist())
        sel_name = st.selectbox("Medicine name", names)

filtered = df.copy()
if sel_city != "All cities":
    filtered = filtered[filtered["city_area"] == sel_city]
if sel_name != "All medicines":
    filtered = filtered[filtered["medicine_name"] == sel_name]

if filtered.empty:
    st.warning("No approved listings match those filters.")
else:
    c1, c2 = st.columns(2, gap="medium")

    with c1:
        with st.container(border=True, key="dash_chart_name"):
            st.markdown(
                "<div class='dash-section-title'>Approved packs by medicine</div>"
                "<div class='dash-section-sub'>Total sealed packs currently listed</div>",
                unsafe_allow_html=True,
            )
            by_name = filtered.groupby("medicine_name", as_index=False)["quantity"].sum().sort_values("quantity", ascending=True)
            max_name = int(by_name["quantity"].max()) if not by_name.empty else 1
            fig_name = px.bar(
                by_name,
                x="quantity",
                y="medicine_name",
                orientation="h",
                text="quantity",
                color_discrete_sequence=["#346EAA"],
                labels={"quantity": "Packs", "medicine_name": ""},
            )
            fig_name.update_traces(
                marker_cornerradius=8,
                textposition="outside",
                textfont=dict(color="#346EAA", size=13, family="Inter, sans-serif", weight="bold"),
                hovertemplate="<b>%{y}</b><br>%{x} pack(s)<extra></extra>",
            )
            fig_name.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#000000", family="Inter, sans-serif", size=13),
                margin=dict(l=4, r=32, t=8, b=8),
                height=310,
                bargap=0.34,
                xaxis=dict(
                    showgrid=True,
                    gridcolor="rgba(0,0,0,0.06)",
                    zeroline=False,
                    title="",
                    dtick=1,
                    range=[0, max_name * 1.18],
                    tickfont=dict(color="#4A4A52", size=12),
                ),
                yaxis=dict(showgrid=False, title="", tickfont=dict(color="#000000", size=13)),
                showlegend=False,
            )
            st.plotly_chart(fig_name, use_container_width=True, config={"displayModeBar": False})

    with c2:
        with st.container(border=True, key="dash_chart_city"):
            st.markdown(
                "<div class='dash-section-title'>Approved packs by city</div>"
                "<div class='dash-section-sub'>Regional breakdown of available inventory</div>",
                unsafe_allow_html=True,
            )
            by_city = filtered.groupby("city_area", as_index=False)["quantity"].sum().sort_values("quantity", ascending=False)
            max_city = int(by_city["quantity"].max()) if not by_city.empty else 1
            fig_city = px.bar(
                by_city,
                x="city_area",
                y="quantity",
                text="quantity",
                color_discrete_sequence=["#96B5D8"],
                labels={"quantity": "Packs", "city_area": ""},
            )
            fig_city.update_traces(
                marker_cornerradius=8,
                textposition="outside",
                textfont=dict(color="#000000", size=13, family="Inter, sans-serif", weight="bold"),
                hovertemplate="<b>%{x}</b><br>%{y} pack(s)<extra></extra>",
            )
            fig_city.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#000000", family="Inter, sans-serif", size=13),
                margin=dict(l=4, r=12, t=18, b=8),
                height=310,
                bargap=0.38,
                xaxis=dict(showgrid=False, title="", tickfont=dict(color="#000000", size=13)),
                yaxis=dict(
                    showgrid=True,
                    gridcolor="rgba(0,0,0,0.06)",
                    zeroline=False,
                    title="",
                    dtick=1,
                    range=[0, max_city * 1.22],
                    tickfont=dict(color="#4A4A52", size=12),
                ),
                showlegend=False,
            )
            st.plotly_chart(fig_city, use_container_width=True, config={"displayModeBar": False})

    with st.container(border=True, key="dash_table_card"):
        st.markdown(
            f"<div class='dash-section-title'>Approved unsold listings ({len(filtered)})</div>"
            f"<div class='dash-section-sub'>Every pack listed below has passed admin photo review</div>",
            unsafe_allow_html=True,
        )
        display_df = filtered[["medicine_name", "strength", "quantity", "expiry_date", "city_area", "status"]].rename(
            columns={
                "medicine_name": "Medicine",
                "strength": "Strength",
                "quantity": "Packs",
                "expiry_date": "Expiry Date",
                "city_area": "City / Area",
                "status": "Status",
            }
        )
        st.dataframe(display_df, use_container_width=True, hide_index=True)

render_disclaimer()
