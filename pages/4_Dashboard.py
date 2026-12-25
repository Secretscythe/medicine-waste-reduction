"""Page 4: Medicine Availability Dashboard — Data-First UI (Approved Unsold Listings Only)."""

from __future__ import annotations

from datetime import datetime
import html
import re

import plotly.express as px
import streamlit as st

from utils.auth import get_current_user, render_admin_signed_out_gate, require_role
from utils.db import get_approved_medicines_df, get_dashboard_metrics, init_db
from utils.style import apply_v2_theme, render_disclaimer, render_topbar

st.set_page_config(
    page_title="Dashboard | Medicine Waste Reduction",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)
init_db()
apply_v2_theme()
render_topbar(right_status="Admin: dashboard")

if get_current_user() is None:
    render_admin_signed_out_gate()

require_role(("admin", "master_admin"), "Dashboard")


def _format_expiry(raw: str) -> str:
    """Format expiry strings consistently as 'Mon YYYY' (e.g. 'Mar 2028')."""
    text = str(raw).strip()
    if not text:
        return "—"
    m = re.match(r"^(\d{1,2})\s*/\s*(\d{4})$", text)
    if m:
        month, year = int(m.group(1)), int(m.group(2))
        if 1 <= month <= 12:
            return datetime(year, month, 1).strftime("%b %Y")
    for fmt in ("%Y-%m-%d", "%Y-%m", "%b %Y", "%B %Y", "%m-%Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%b %Y")
        except ValueError:
            continue
    return text


FONT_STACK = 'Inter, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'

st.markdown(
    """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');

html, body, .stApp, [class*="css"],
h1, h2, h3, h4, h5, h6,
p, li, span:not([data-testid="stIconMaterial"]):not([class*="material"]):not([translate="no"]), label, div, button, input, select, textarea,
[data-testid="stMarkdownContainer"],
[data-baseweb="select"],
[data-baseweb="select"] *,
[data-testid="stSelectbox"] *,
table, th, td,
[data-testid="stDataFrame"],
[data-testid="stDataFrame"] *,
.js-plotly-plot text,
.js-plotly-plot tspan {
  font-family: Inter, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif !important;
  font-style: normal !important;
  letter-spacing: 0 !important;
}
[data-testid="stIconMaterial"],
.material-symbols-rounded,
.material-symbols-outlined,
.material-icons,
[data-baseweb="input"] button span,
span[translate="no"] {
  font-family: "Material Symbols Rounded", "Material Symbols Outlined", "Material Icons" !important;
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: #EAEAEE !important;
  color: #000000 !important;
}

.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 1200px !important;
  padding-top: 0 !important;
  padding-bottom: 48px !important;
  padding-left: 40px !important;
  padding-right: 40px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  box-sizing: border-box !important;
}

/* Page header */
.dash-header {
  margin: 32px 0 24px;
}
.dash-title {
  font-size: 28px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  letter-spacing: -0.01em !important;
  color: #000000 !important;
  margin: 0 0 8px !important;
}
.dash-subtitle {
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #4A5560 !important;
  margin: 0 !important;
}

/* Unified KPI panel */
.dash-kpi-panel {
  background: #FFFFFF;
  border: 1px solid #D5D7DD;
  border-radius: 8px;
  box-shadow: none !important;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  margin-bottom: 24px;
  overflow: hidden;
}
.dash-kpi-cell {
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
  border-right: 1px solid #E3E5EA;
}
.dash-kpi-cell:last-child {
  border-right: none;
}
.dash-kpi-label {
  font-size: 14px !important;
  font-weight: 500 !important;
  color: #4A5560 !important;
  line-height: 1.4 !important;
}
.dash-kpi-value {
  font-size: 32px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  line-height: 1.15 !important;
  font-variant-numeric: tabular-nums !important;
}
.dash-kpi-desc {
  font-size: 13px !important;
  font-weight: 400 !important;
  color: #5B6770 !important;
  line-height: 1.4 !important;
}

/* Filter toolbar */
.st-key-dash_filter_card {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 16px !important;
  margin-bottom: 16px !important;
  box-shadow: none !important;
}
.st-key-dash_filter_card [data-testid="stVerticalBlock"] {
  gap: 0 !important;
}
.st-key-dash_filter_card .stSelectbox label {
  margin-bottom: 8px !important;
}
.st-key-dash_filter_card .stSelectbox label p {
  font-size: 14px !important;
  font-weight: 500 !important;
  color: #2B333B !important;
  line-height: 1.35 !important;
  text-transform: none !important;
}
.st-key-dash_filter_card .stSelectbox [data-baseweb="select"] > div {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  min-height: 40px !important;
  font-size: 15px !important;
  font-weight: 400 !important;
  color: #000000 !important;
}
.st-key-dash_filter_card .stSelectbox [data-baseweb="select"] * {
  font-size: 15px !important;
  font-weight: 400 !important;
  color: #000000 !important;
}
.st-key-dash_filter_card .stSelectbox [data-baseweb="select"] > div:focus-within {
  border: 1px solid #346EAA !important;
}

/* Content panels (table and charts) */
.st-key-dash_table_card,
.st-key-dash_chart_name,
.st-key-dash_chart_city {
  background: #FFFFFF !important;
  border: 1px solid #D5D7DD !important;
  border-radius: 8px !important;
  padding: 20px !important;
  margin-bottom: 24px !important;
  box-shadow: none !important;
}
.dash-panel-heading {
  font-size: 18px !important;
  font-weight: 600 !important;
  color: #000000 !important;
  line-height: 1.35 !important;
  margin: 0 0 16px !important;
  text-transform: none !important;
}

/* Table */
.dash-table-wrap {
  width: 100%;
  max-height: 440px;
  overflow-x: auto;
  overflow-y: auto;
  border: 1px solid #E3E5EA;
  border-radius: 8px;
  background: #FFFFFF;
}
.dash-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 15px;
  font-weight: 400;
  line-height: 1.5;
  color: #2B333B;
  text-align: left;
}
.dash-table thead th {
  position: sticky;
  top: 0;
  z-index: 2;
  background: #F3F4F7;
  color: #2B333B !important;
  font-size: 13px !important;
  font-weight: 600 !important;
  text-transform: none !important;
  height: 44px;
  padding: 0 16px;
  border: none !important;
  border-bottom: 1px solid #E3E5EA !important;
  white-space: nowrap;
}
.dash-table tbody tr {
  background: #FFFFFF;
  height: 44px;
}
.dash-table tbody td {
  height: 44px;
  padding: 0 16px;
  border: none !important;
  border-bottom: 1px solid #E3E5EA !important;
  color: #2B333B !important;
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  vertical-align: middle;
  white-space: nowrap;
}
.dash-table tbody td.dash-med-cell {
  color: #000000 !important;
}
.dash-table tbody tr:last-child td {
  border-bottom: none !important;
}
.dash-num {
  text-align: right !important;
  font-variant-numeric: tabular-nums !important;
}
.dash-tabular {
  font-variant-numeric: tabular-nums !important;
}
.dash-status {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 15px !important;
  font-weight: 400 !important;
  line-height: 1.5 !important;
  color: #2B333B !important;
}
.dash-status-dot {
  width: 8px;
  height: 8px;
  border-radius: 999px;
  background: #346EAA;
  flex-shrink: 0;
}

/* Tabular numbers on Plotly chart labels */
.js-plotly-plot text,
.js-plotly-plot tspan {
  font-variant-numeric: tabular-nums !important;
}

/* Empty state */
.dash-empty {
  background: #FFFFFF;
  border: 1px solid #D5D7DD;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 24px;
  font-size: 15px !important;
  font-weight: 400 !important;
  color: #4A5560 !important;
}

/* Responsive mobile layout */
@media (max-width: 768px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-left: 16px !important;
    padding-right: 16px !important;
  }
  .dash-header {
    margin: 24px 0 16px;
  }
  .dash-kpi-panel {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .dash-kpi-cell {
    padding: 16px;
    border-bottom: 1px solid #E3E5EA;
  }
  .dash-kpi-cell:nth-child(2n) {
    border-right: none;
  }
  .dash-kpi-cell:nth-last-child(-n+2) {
    border-bottom: none;
  }
}
@media (max-width: 480px) {
  .dash-kpi-panel {
    grid-template-columns: 1fr;
  }
  .dash-kpi-cell {
    border-right: none;
    border-bottom: 1px solid #E3E5EA;
  }
  .dash-kpi-cell:last-child {
    border-bottom: none;
  }
}
</style>""",
    unsafe_allow_html=True,
)

metrics = get_dashboard_metrics()
df = get_approved_medicines_df()
loaded_at = datetime.now().strftime("%b %d, %Y at %I:%M %p").replace(" 0", " ")

# Page header
st.markdown(
    f'<div class="dash-header">'
    f'<div class="dash-title">Medicine availability</div>'
    f'<p class="dash-subtitle">Approved, unsold medicines across all cities. Updated {loaded_at}.</p>'
    f'</div>',
    unsafe_allow_html=True,
)

# Unified 4-column KPI panel
st.markdown(
    f'<div class="dash-kpi-panel">'
    f'<div class="dash-kpi-cell">'
    f'<div class="dash-kpi-label">Approved listings</div>'
    f'<div class="dash-kpi-value">{metrics["approved_listings"]}</div>'
    f'<div class="dash-kpi-desc">Admin-approved unsold listings</div>'
    f'</div>'
    f'<div class="dash-kpi-cell">'
    f'<div class="dash-kpi-label">Packs available</div>'
    f'<div class="dash-kpi-value">{metrics["approved_units"]}</div>'
    f'<div class="dash-kpi-desc">Total sealed packs across approved listings</div>'
    f'</div>'
    f'<div class="dash-kpi-cell">'
    f'<div class="dash-kpi-label">Waiting for review</div>'
    f'<div class="dash-kpi-value">{metrics["pending_reviews"]}</div>'
    f'<div class="dash-kpi-desc">Pending donations and pickup checks</div>'
    f'</div>'
    f'<div class="dash-kpi-cell">'
    f'<div class="dash-kpi-label">Deliveries completed</div>'
    f'<div class="dash-kpi-value">{metrics["deliveries_completed"]}</div>'
    f'<div class="dash-kpi-desc">Orders verified and delivered</div>'
    f'</div>'
    f'</div>',
    unsafe_allow_html=True,
)

if df.empty:
    st.markdown(
        '<div class="dash-empty">No approved, unsold medicines are currently available.</div>',
        unsafe_allow_html=True,
    )
    render_disclaimer()
    st.stop()

# Filter toolbar directly above the table
with st.container(key="dash_filter_card"):
    f1, f2 = st.columns(2, gap="medium")
    with f1:
        cities = ["All cities"] + sorted(df["city_area"].dropna().unique().tolist())
        sel_city = st.selectbox("City or area", cities)
    with f2:
        names = ["All medicines"] + sorted(df["medicine_name"].dropna().unique().tolist())
        sel_name = st.selectbox("Medicine", names)

filtered = df.copy()
if sel_city != "All cities":
    filtered = filtered[filtered["city_area"] == sel_city]
if sel_name != "All medicines":
    filtered = filtered[filtered["medicine_name"] == sel_name]

if filtered.empty:
    st.markdown(
        '<div class="dash-empty">No approved listings match the selected filters.</div>',
        unsafe_allow_html=True,
    )
else:
    # Main content: Table first
    with st.container(key="dash_table_card"):
        st.markdown('<div class="dash-panel-heading">Approved unsold listings</div>', unsafe_allow_html=True)
        rows_html = []
        for _, r in filtered.iterrows():
            med = html.escape(str(r["medicine_name"]))
            strength = html.escape(str(r["strength"]))
            qty = int(r["quantity"])
            expiry = html.escape(_format_expiry(str(r["expiry_date"])))
            city = html.escape(str(r["city_area"]))
            status = html.escape(str(r["status"]))
            rows_html.append(
                f"<tr>"
                f"<td class='dash-med-cell'>{med}</td>"
                f"<td>{strength}</td>"
                f"<td class='dash-num'>{qty}</td>"
                f"<td class='dash-tabular'>{expiry}</td>"
                f"<td>{city}</td>"
                f"<td><span class='dash-status'><span class='dash-status-dot'></span>{status}</span></td>"
                f"</tr>"
            )
        st.markdown(
            "<div class='dash-table-wrap'>"
            "<table class='dash-table'>"
            "<thead><tr>"
            "<th>Medicine</th>"
            "<th>Strength</th>"
            "<th class='dash-num'>Packs</th>"
            "<th>Expiry date</th>"
            "<th>City or area</th>"
            "<th>Status</th>"
            "</tr></thead>"
            f"<tbody>{''.join(rows_html)}</tbody>"
            "</table></div>",
            unsafe_allow_html=True,
        )

    # Charts side by side below the table (stacked on mobile)
    c1, c2 = st.columns(2, gap="medium")

    with c1:
        with st.container(key="dash_chart_name"):
            st.markdown('<div class="dash-panel-heading">Approved packs by medicine</div>', unsafe_allow_html=True)
            by_name = filtered.groupby("medicine_name", as_index=False)["quantity"].sum().sort_values("quantity", ascending=True)
            max_name = int(by_name["quantity"].max()) if not by_name.empty else 1
            fig_name = px.bar(
                by_name,
                x="quantity",
                y="medicine_name",
                orientation="h",
                text="quantity",
                labels={"quantity": "Packs", "medicine_name": ""},
            )
            fig_name.update_traces(
                marker_color="#346EAA",
                marker_line_width=0,
                textposition="outside",
                textfont=dict(color="#4A5560", size=13, family=FONT_STACK),
                hovertemplate="%{y}: %{x} pack(s)<extra></extra>",
            )
            fig_name.update_layout(
                title=None,
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(color="#4A5560", family=FONT_STACK, size=13),
                margin=dict(l=0, r=32, t=8, b=8),
                height=296,
                bargap=0.36,
                xaxis=dict(
                    showgrid=True,
                    gridcolor="#E3E5EA",
                    zeroline=False,
                    title="",
                    dtick=1,
                    range=[0, max_name * 1.2],
                    tickfont=dict(color="#4A5560", size=13, family=FONT_STACK),
                ),
                yaxis=dict(
                    showgrid=False,
                    title="",
                    tickfont=dict(color="#4A5560", size=13, family=FONT_STACK),
                ),
                showlegend=False,
            )
            st.plotly_chart(fig_name, use_container_width=True, config={"displayModeBar": False})

    with c2:
        with st.container(key="dash_chart_city"):
            st.markdown('<div class="dash-panel-heading">Distribution by city</div>', unsafe_allow_html=True)
            by_city = filtered.groupby("city_area", as_index=False)["quantity"].sum().sort_values("quantity", ascending=False)
            total_filtered_packs = int(filtered["quantity"].sum())
            fig_city = px.pie(
                by_city,
                names="city_area",
                values="quantity",
                hole=0.6,
                color_discrete_sequence=["#346EAA", "#96B5D8", "#C9D6E8", "#EAEAEE"],
            )
            fig_city.update_traces(
                texttemplate="%{value}",
                textposition="outside",
                textfont=dict(size=13, family=FONT_STACK, color="#4A5560"),
                marker=dict(line=dict(color="#FFFFFF", width=2)),
                hovertemplate="%{label}: %{value} pack(s) (%{percent})<extra></extra>",
            )
            fig_city.update_layout(
                title=None,
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(color="#4A5560", family=FONT_STACK, size=13),
                margin=dict(l=16, r=16, t=16, b=40),
                height=296,
                legend=dict(
                    orientation="h",
                    yanchor="top",
                    y=-0.08,
                    xanchor="center",
                    x=0.5,
                    font=dict(size=13, color="#4A5560", family=FONT_STACK),
                ),
                annotations=[
                    dict(
                        text=f"<span style='font-size:24px;font-weight:600;color:#000000'>{total_filtered_packs}</span><br><span style='font-size:13px;color:#4A5560'>packs</span>",
                        x=0.5,
                        y=0.5,
                        font=dict(family=FONT_STACK),
                        showarrow=False,
                    )
                ],
            )
            st.plotly_chart(fig_city, use_container_width=True, config={"displayModeBar": False})

render_disclaimer()
