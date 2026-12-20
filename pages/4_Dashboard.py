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

st.html(
    """
    <style>
    .dash-hero {
        background: linear-gradient(135deg, #E8F5FC 0%, #F7FBFD 65%, #F2EEFB 100%);
        border: 1px solid #CBE4F0;
        border-radius: 16px;
        padding: 1.5rem 1.8rem;
        margin: 1.2rem 0 1.35rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
    }
    .dash-kpi-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 16px;
        margin-bottom: 1.5rem;
    }
    .dash-kpi {
        background: #FFFFFF;
        border: 1px solid #CFE0D8;
        border-radius: 14px;
        padding: 1.2rem 1.35rem;
        box-shadow: 0 4px 14px rgba(15, 31, 23, 0.04);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-height: 128px;
    }
    .dash-kpi-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.45rem;
    }
    .dash-kpi-label {
        font-size: 0.86rem;
        font-weight: 600;
        color: #3D5A4C;
    }
    .dash-kpi-icon {
        width: 34px;
        height: 34px;
        border-radius: 10px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.05rem;
    }
    .dash-kpi-val {
        font-size: 2.15rem;
        font-weight: 800;
        color: #14532D;
        line-height: 1.1;
        letter-spacing: -0.03em;
    }
    .dash-kpi-sub {
        font-size: 0.8rem;
        font-weight: 600;
        color: #4A685A;
        margin-top: 0.4rem;
    }
    .dash-section-card {
        background: #FFFFFF;
        border: 1px solid #D5E4EC;
        border-radius: 16px;
        padding: 1.15rem 1.35rem 0.6rem;
        box-shadow: 0 4px 16px rgba(15, 31, 23, 0.04);
        margin-bottom: 1.25rem;
    }
    .dash-section-title {
        font-size: 1.02rem;
        font-weight: 700;
        color: #0F1F17;
        margin-bottom: 0.35rem;
    }
    @media (max-width: 780px) {
        .dash-kpi-grid { grid-template-columns: 1fr; }
    }
    </style>
    """
)

metrics = get_dashboard_metrics()

# Clean hero header
st.html(
    """
    <div class="dash-hero">
        <div>
            <h1 style="margin:0 0 0.3rem; font-size:1.85rem;">Medicine availability dashboard</h1>
            <p style="margin:0; color:#2E493C; font-size:0.95rem;">
                Live overview of <strong>admin-approved, unsold</strong> medicines available by name and by city.
            </p>
        </div>
        <div>
            <span class="v2-pill pill-green">Admin-verified inventory</span>
        </div>
    </div>
    """
)

# Equal-height KPI cards
st.html(
    f"""
    <div class="dash-kpi-grid">
        <div class="dash-kpi" style="border-top: 4px solid #14532D;">
            <div class="dash-kpi-top">
                <span class="dash-kpi-label">Approved medicines available</span>
                <span class="dash-kpi-icon" style="background:#DCFCE7;">💊</span>
            </div>
            <div class="dash-kpi-val">{metrics['approved_listings']}</div>
            <div class="dash-kpi-sub">{metrics['approved_units']} total sealed packs ready</div>
        </div>
        <div class="dash-kpi" style="border-top: 4px solid #BFE3F5;">
            <div class="dash-kpi-top">
                <span class="dash-kpi-label">Deliveries completed</span>
                <span class="dash-kpi-icon" style="background:#E0F2FE;">📦</span>
            </div>
            <div class="dash-kpi-val">{metrics['deliveries_completed']}</div>
            <div class="dash-kpi-sub">Double-checked by admin &amp; driver</div>
        </div>
        <div class="dash-kpi" style="border-top: 4px solid #B7A6E8;">
            <div class="dash-kpi-top">
                <span class="dash-kpi-label">Waiting for admin review</span>
                <span class="dash-kpi-icon" style="background:#EDE8FB;">🛡️</span>
            </div>
            <div class="dash-kpi-val">{metrics['pending_reviews']}</div>
            <div class="dash-kpi-sub">Donations &amp; pickup checks in queue</div>
        </div>
    </div>
    """
)

df = get_approved_medicines_df()
if df.empty:
    st.info("No approved, unsold medicines are currently available.")
    render_disclaimer()
    st.stop()

# Filter controls
with st.container(border=True):
    st.markdown("<div class='dash-section-title'>Filter availability</div>", unsafe_allow_html=True)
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
        with st.container(border=True):
            st.markdown("<div class='dash-section-title'>Approved packs by medicine name</div>", unsafe_allow_html=True)
            by_name = filtered.groupby("medicine_name", as_index=False)["quantity"].sum().sort_values("quantity", ascending=True)
            fig_name = px.bar(
                by_name,
                x="quantity",
                y="medicine_name",
                orientation="h",
                text="quantity",
                color_discrete_sequence=["#14532D"],
                labels={"quantity": "Packs", "medicine_name": ""},
            )
            fig_name.update_traces(
                marker_cornerradius=7,
                textposition="outside",
                textfont=dict(color="#14532D", size=12, family="Inter, sans-serif"),
                hovertemplate="<b>%{y}</b><br>%{x} pack(s)<extra></extra>",
            )
            fig_name.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(color="#0F1F17", family="Inter, sans-serif", size=12),
                margin=dict(l=6, r=28, t=12, b=10),
                height=310,
                xaxis=dict(showgrid=True, gridcolor="#EEF4F7", zeroline=False, title="", rangemode="tozero"),
                yaxis=dict(showgrid=False, title=""),
                showlegend=False,
            )
            st.plotly_chart(fig_name, use_container_width=True)

    with c2:
        with st.container(border=True):
            st.markdown("<div class='dash-section-title'>Approved packs by city or area</div>", unsafe_allow_html=True)
            by_city = filtered.groupby("city_area", as_index=False)["quantity"].sum().sort_values("quantity", ascending=False)
            fig_city = px.bar(
                by_city,
                x="city_area",
                y="quantity",
                text="quantity",
                color_discrete_sequence=["#B7A6E8"],
                labels={"quantity": "Packs", "city_area": ""},
            )
            fig_city.update_traces(
                marker_cornerradius=7,
                textposition="outside",
                textfont=dict(color="#3B2B6E", size=12, family="Inter, sans-serif"),
                hovertemplate="<b>%{x}</b><br>%{y} pack(s)<extra></extra>",
            )
            fig_city.update_layout(
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(color="#0F1F17", family="Inter, sans-serif", size=12),
                margin=dict(l=6, r=14, t=12, b=10),
                height=310,
                xaxis=dict(showgrid=False, title=""),
                yaxis=dict(showgrid=True, gridcolor="#EEF4F7", zeroline=False, title="", rangemode="tozero"),
                showlegend=False,
            )
            st.plotly_chart(fig_city, use_container_width=True)

    with st.container(border=True):
        st.markdown(
            f"<div class='dash-section-title'>Approved unsold listings ({len(filtered)})</div>",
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
