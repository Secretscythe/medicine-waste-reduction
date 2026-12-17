"""Page 4: Medicine Availability & Expiry Dashboard."""

from __future__ import annotations

import plotly.express as px
import streamlit as st

from utils.db import get_donations_df, get_summary_metrics, init_db
from utils.ui import apply_custom_theme, render_disclaimer, render_top_navbar

st.set_page_config(page_title="Availability Dashboard | MedShare", page_icon="📊", layout="wide")
init_db()
apply_custom_theme()
render_top_navbar(active="Dashboard", dark=True)

st.title("Medicine Availability & Expiry Dashboard")
st.markdown(
    "Live overview of available, in-date medicines by category, city, and expiry window. "
    "Expired items are automatically filtered out on every page load."
)

metrics = get_summary_metrics()
k1, k2, k3, k4 = st.columns(4)
k1.metric("Available Listings", metrics["available_listings"])
k2.metric("Total Units Available", metrics["available_units"])
k3.metric("Donations Completed", metrics["completed_donations"])
k4.metric("Expiring Soon (<3 months)", metrics["expiring_soon"])

df = get_donations_df(include_private=False, include_expired=False)
active_df = df[df["status"].isin(["Listed", "Requested", "Accepted"])].copy() if not df.empty else df

if active_df.empty:
    st.info("No active medicines available right now. Visit the Donate page to add a listing.")
    render_disclaimer()
    st.stop()

# Filters
st.markdown("### Filter Availability")
fc1, fc2, fc3, fc4 = st.columns(4)
with fc1:
    cities = ["All"] + sorted(active_df["city"].dropna().unique().tolist())
    f_city = st.selectbox("City / Area", cities)
with fc2:
    categories = ["All"] + sorted(active_df["category"].dropna().unique().tolist())
    f_cat = st.selectbox("Category", categories)
with fc3:
    f_band = st.selectbox("Expiry Window", ["All", "Green (>6m)", "Amber (3–6m)", "Red (<3m)"])
with fc4:
    f_status = st.selectbox("Status", ["Listed (Available)", "All Active"])

filtered = active_df.copy()
if f_city != "All":
    filtered = filtered[filtered["city"] == f_city]
if f_cat != "All":
    filtered = filtered[filtered["category"] == f_cat]
if f_band != "All":
    band_key = f_band.split(" ")[0]
    filtered = filtered[filtered["expiry_band"] == band_key]
if f_status == "Listed (Available)":
    filtered = filtered[filtered["status"] == "Listed"]

if filtered.empty:
    st.warning("No medicines match the selected filters.")
else:
    ch1, ch2, ch3 = st.columns([1.2, 1.1, 0.9])

    with ch1:
        by_cat = filtered.groupby("category", as_index=False)["quantity"].sum().sort_values("quantity", ascending=True)
        fig_cat = px.bar(
            by_cat,
            x="quantity",
            y="category",
            orientation="h",
            title="Available Units by Medicine Type",
            color_discrete_sequence=["#14532D"],
            labels={"quantity": "Units", "category": ""},
            template="plotly_white",
        )
        fig_cat.update_layout(
            plot_bgcolor="#F7FBFD",
            paper_bgcolor="#FFFFFF",
            font=dict(color="#0F1F17"),
            margin=dict(l=10, r=15, t=42, b=15),
            height=330,
        )
        st.plotly_chart(fig_cat, use_container_width=True)

    with ch2:
        by_city = filtered.groupby("city", as_index=False)["quantity"].sum().sort_values("quantity", ascending=False)
        fig_city = px.bar(
            by_city,
            x="city",
            y="quantity",
            title="Available Units by City / Area",
            color_discrete_sequence=["#B7A6E8"],
            labels={"quantity": "Units", "city": ""},
            template="plotly_white",
        )
        fig_city.update_layout(
            plot_bgcolor="#F7FBFD",
            paper_bgcolor="#FFFFFF",
            font=dict(color="#0F1F17"),
            margin=dict(l=10, r=15, t=42, b=15),
            height=330,
        )
        st.plotly_chart(fig_city, use_container_width=True)

    with ch3:
        by_band = filtered.groupby("expiry_band", as_index=False)["quantity"].sum()
        fig_band = px.pie(
            by_band,
            names="expiry_band",
            values="quantity",
            hole=0.52,
            title="Expiry Shelf-Life Bands",
            color="expiry_band",
            color_discrete_map={"Green": "#14532D", "Amber": "#BFE3F5", "Red": "#B7A6E8"},
            template="plotly_white",
        )
        fig_band.update_layout(
            paper_bgcolor="#FFFFFF",
            font=dict(color="#0F1F17"),
            margin=dict(l=10, r=10, t=42, b=15),
            height=330,
            legend=dict(orientation="h", y=-0.12),
        )
        st.plotly_chart(fig_band, use_container_width=True)

    # Expiring soon alert section
    soon_df = filtered[filtered["expiry_band"] == "Red"].sort_values("days_left")
    if not soon_df.empty:
        st.markdown("### Priority: Items Expiring Within 3 Months")
        st.dataframe(
            soon_df[["medicine_name", "strength", "category", "quantity", "city", "expiry_date", "days_left", "status"]],
            use_container_width=True,
            hide_index=True,
        )

    st.markdown("### Available Medicine Listings")
    display_cols = [
        "id",
        "medicine_name",
        "strength",
        "category",
        "quantity",
        "city",
        "expiry_date",
        "days_left",
        "expiry_band",
        "packaging_condition",
        "status",
    ]
    st.dataframe(
        filtered[display_cols].sort_values("days_left"),
        use_container_width=True,
        hide_index=True,
    )

render_disclaimer()
