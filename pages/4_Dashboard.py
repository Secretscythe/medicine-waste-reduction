"""Page 4: Medicine Availability Dashboard (v2 — Approved Unsold Listings Only)."""

from __future__ import annotations

import plotly.express as px
import streamlit as st

from utils.db import get_approved_medicines_df, get_dashboard_metrics, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(page_title="Dashboard | Medicine Waste Reduction", page_icon="📊", layout="wide")
init_db()
apply_v2_theme()
render_topbar()

st.markdown("<div style='height:1.1rem;'></div>", unsafe_allow_html=True)
st.title("Medicine availability dashboard")
st.markdown("Live counts of **admin-approved, unsold** medicines available by name and by city.")

metrics = get_dashboard_metrics()
k1, k2, k3 = st.columns(3)
k1.metric("Approved medicines available", metrics["approved_listings"], f"{metrics['approved_units']} total packs")
k2.metric("Deliveries completed", metrics["deliveries_completed"])
k3.metric("Waiting for admin review", metrics["pending_reviews"])

df = get_approved_medicines_df()
if df.empty:
    st.info("No approved, unsold medicines are currently available.")
    render_disclaimer()
    st.stop()

st.markdown("### Filter availability")
f1, f2 = st.columns(2)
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
    c1, c2 = st.columns(2, gap="large")
    with c1:
        by_name = filtered.groupby("medicine_name", as_index=False)["quantity"].sum().sort_values("quantity", ascending=True)
        fig_name = px.bar(
            by_name,
            x="quantity",
            y="medicine_name",
            orientation="h",
            title="Approved packs available by medicine name",
            color_discrete_sequence=["#14532D"],
            labels={"quantity": "Packs", "medicine_name": ""},
        )
        fig_name.update_layout(
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#F7FBFD",
            font=dict(color="#0F1F17", family="Inter, sans-serif"),
            margin=dict(l=10, r=15, t=42, b=15),
            height=330,
        )
        st.plotly_chart(fig_name, use_container_width=True)

    with c2:
        by_city = filtered.groupby("city_area", as_index=False)["quantity"].sum().sort_values("quantity", ascending=False)
        fig_city = px.bar(
            by_city,
            x="city_area",
            y="quantity",
            title="Approved packs available by city or area",
            color_discrete_sequence=["#B7A6E8"],
            labels={"quantity": "Packs", "city_area": ""},
        )
        fig_city.update_layout(
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#F7FBFD",
            font=dict(color="#0F1F17", family="Inter, sans-serif"),
            margin=dict(l=10, r=15, t=42, b=15),
            height=330,
        )
        st.plotly_chart(fig_city, use_container_width=True)

    st.markdown("### Approved unsold listings")
    st.dataframe(
        filtered[["id", "medicine_name", "strength", "quantity", "expiry_date", "city_area", "status"]],
        use_container_width=True,
        hide_index=True,
    )

render_disclaimer()
