import duckdb
import plotly.express as px
import streamlit as st

import db

# Page configuration (wide layout and expanded sidebar for easy navigation)
st.set_page_config(
    page_title="Supply Chain Performance Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Subtle, dark-theme friendly color palette
PRIMARY_COLOR = "#4E8DF5"   # Slate blue
ACCENT_TEAL = "#2CA6A4"     # Muted teal
ACCENT_AMBER = "#D99B26"    # Muted amber
ACCENT_CORAL = "#D95F59"    # Muted coral red

MODE_COLORS = {
    "First Class": ACCENT_CORAL,
    "Second Class": ACCENT_AMBER,
    "Same Day": PRIMARY_COLOR,
    "Standard Class": ACCENT_TEAL,
}

SEGMENT_COLORS = {
    "Champions": ACCENT_TEAL,
    "Loyal": PRIMARY_COLOR,
    "At Risk": ACCENT_AMBER,
    "Lost": ACCENT_CORAL,
}

# Shared Plotly layout defaults for consistent margins, typography, and dark background integration
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(size=13),
    title_font=dict(size=16),
    margin=dict(l=16, r=16, t=52, b=16),
)


@st.cache_resource
def get_con() -> duckdb.DuckDBPyConnection:
    return db.get_connection()


con = get_con()

# ---- Dashboard Header ----
st.title("📦 Supply Chain Performance Analytics")
st.caption(
    "Delivery performance, regional risk, product replenishment burden, market reliability, "
    "and customer RFM segmentation over 180k orders — computed in DuckDB."
)

# ---- Sidebar Filters & Navigation ----
category_options_df = db.run_query("category_options", con)

with st.sidebar:
    st.header("Dashboard Controls")
    selected_category = st.selectbox(
        "Product Category",
        options=["All categories"] + category_options_df["category"].tolist(),
        help="Filters the Late Shipment Explorer table at the bottom of the dashboard.",
    )
    st.caption("Filter applies to the **Late Shipment Explorer** table.")

    st.divider()

    st.subheader("Quick Navigation")
    st.markdown(
        "- [Supply Chain Overview](#supply-chain-overview)\n"
        "- [Delivery Performance by Shipping Mode](#delivery-performance-by-shipping-mode)\n"
        "- [Regional Delivery Performance](#regional-delivery-performance)\n"
        "- [Product Replenishment Analysis](#product-replenishment-analysis)\n"
        "- [Market Performance](#market-performance)\n"
        "- [Customer RFM Segmentation](#customer-rfm-segmentation)\n"
        "- [Late Shipment Explorer](#late-shipment-explorer)"
    )

    st.divider()
    st.caption("Source: DataCo Smart Supply Chain Dataset (180,519 orders)")

category_param = None if selected_category == "All categories" else selected_category

# ---- 1. Supply Chain Overview ----
st.header("Supply Chain Overview")

mode_df = db.run_query("late_shipment_by_mode", con)
overall_late_pct = round(mode_df["late_orders"].sum() / mode_df["total_orders"].sum() * 100, 1)

col1, col2, col3 = st.columns(3, gap="medium")
col1.metric(
    label="Orders in Dataset",
    value="180,519",
    help="Total historical order records loaded from the DataCo Supply Chain dataset.",
    border=True,
)
col2.metric(
    label="Overall Late-Delivery Rate",
    value=f"{overall_late_pct}%",
    help="Share of all orders flagged with late-delivery risk across all shipping modes.",
    border=True,
)
col3.metric(
    label="Shipping Modes",
    value=f"{len(mode_df)}",
    help="Number of distinct shipping tiers evaluated in the dataset.",
    border=True,
)

st.divider()

# ---- 2. Delivery Performance by Shipping Mode ----
st.header("Delivery Performance by Shipping Mode")

mode_col1, mode_col2 = st.columns([1.2, 1], gap="large")
with mode_col1:
    fig_mode = px.bar(
        mode_df,
        x="shipping_mode",
        y="late_pct",
        color="shipping_mode",
        color_discrete_map=MODE_COLORS,
        text="late_pct",
        title="Late-Delivery Rate by Shipping Mode",
        labels={"late_pct": "Late Delivery (%)", "shipping_mode": "Shipping Mode"},
    )
    fig_mode.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Late Delivery: %{y:.1f}%<extra></extra>",
    )
    fig_mode.update_layout(
        **CHART_LAYOUT,
        height=340,
        showlegend=False,
        xaxis_title=None,
        yaxis=dict(range=[0, 112], ticksuffix="%", showgrid=True),
    )
    st.plotly_chart(fig_mode, width="stretch")

with mode_col2:
    st.markdown("**Shipping Mode Summary**")
    st.caption("Order volume, late-delivery rate, and average delay (in days) per shipping tier.")
    st.dataframe(
        mode_df,
        hide_index=True,
        width="stretch",
        column_config={
            "shipping_mode": st.column_config.TextColumn("Shipping Mode"),
            "total_orders": st.column_config.NumberColumn("Total Orders", format="localized"),
            "late_orders": st.column_config.NumberColumn("Late Orders", format="localized"),
            "late_pct": st.column_config.ProgressColumn(
                "Late Rate (%)",
                format="%.1f%%",
                min_value=0,
                max_value=100,
            ),
            "avg_delay_days": st.column_config.NumberColumn("Avg Delay (Days)", format="%.2f"),
        },
    )

st.divider()

# ---- 3. Regional Delivery Performance ----
st.header("Regional Delivery Performance")

region_df = db.run_query("late_shipment_by_region", con)
heatmap_df = region_df.pivot(index="region", columns="shipping_mode", values="late_pct")

fig_heatmap = px.imshow(
    heatmap_df,
    text_auto=".0f",
    aspect="auto",
    color_continuous_scale=["#1B2A4A", "#2E5A88", "#B97729", "#B83A3A"],
    labels={"x": "Shipping Mode", "y": "Region", "color": "Late (%)"},
    title="Late-Delivery Rate (%) by Region and Shipping Mode",
)
fig_heatmap.update_traces(
    hovertemplate="Region: <b>%{y}</b><br>Shipping Mode: <b>%{x}</b><br>Late Delivery: %{z:.1f}%<extra></extra>",
)
fig_heatmap.update_layout(
    **CHART_LAYOUT,
    height=650,
    xaxis=dict(title=None),
    yaxis=dict(dtick=1, title=None),
    coloraxis_colorbar=dict(title="Late (%)", ticksuffix="%"),
)
st.plotly_chart(fig_heatmap, width="stretch")

st.divider()

# ---- 4. Product Replenishment Analysis ----
st.header("Product Replenishment Analysis")
st.caption(
    "This dataset has no on-hand stock column, so replenishment burden is approximated by "
    "average order quantity x average lead time rather than compared against real inventory."
)

risk_df = db.run_query("reorder_risk_by_product", con)
top_risk_df = risk_df.head(15)

fig_risk = px.bar(
    top_risk_df,
    x="replenishment_burden",
    y="product_name",
    orientation="h",
    color=top_risk_df["risk_quartile"].astype(str),
    color_discrete_map={"1": PRIMARY_COLOR, "2": ACCENT_TEAL, "3": ACCENT_AMBER, "4": ACCENT_CORAL},
    text="replenishment_burden",
    title="Top 15 Products by Replenishment Burden",
    labels={
        "replenishment_burden": "Replenishment Burden Score",
        "product_name": "",
        "color": "Risk Quartile",
    },
)
fig_risk.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside",
    hovertemplate="<b>%{y}</b><br>Burden Score: %{x:.2f}<extra></extra>",
)
fig_risk.update_layout(
    **CHART_LAYOUT,
    height=500,
    yaxis=dict(categoryorder="total ascending", title=None),
    xaxis=dict(range=[0, top_risk_df["replenishment_burden"].max() * 1.15], showgrid=True),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)
st.plotly_chart(fig_risk, width="stretch")

st.markdown("**Top 25 Products — Replenishment Details**")
st.dataframe(
    risk_df,
    hide_index=True,
    width="stretch",
    column_config={
        "product_name": st.column_config.TextColumn("Product Name"),
        "category_name": st.column_config.TextColumn("Category"),
        "order_count": st.column_config.NumberColumn("Orders", format="localized"),
        "avg_order_quantity": st.column_config.NumberColumn("Avg Order Qty", format="%.2f"),
        "avg_lead_time_days": st.column_config.NumberColumn("Avg Lead Time (Days)", format="%.2f"),
        "replenishment_burden": st.column_config.NumberColumn("Burden Score", format="%.2f"),
        "risk_quartile": st.column_config.NumberColumn("Risk Quartile", format="%d"),
    },
)

st.divider()

# ---- 5. Market Performance ----
st.header("Market Performance")
st.caption("No distinct supplier field exists in this dataset — Market stands in as the fulfillment entity.")

market_df = db.run_query("market_reliability", con)
st.dataframe(
    market_df,
    hide_index=True,
    width="stretch",
    column_config={
        "market": st.column_config.TextColumn("Market"),
        "total_orders": st.column_config.NumberColumn("Total Orders", format="localized"),
        "on_time_pct": st.column_config.ProgressColumn(
            "On-Time Rate (%)",
            format="%.1f%%",
            min_value=0,
            max_value=100,
        ),
        "avg_profit_ratio": st.column_config.NumberColumn("Avg Profit Ratio", format="%.3f"),
        "regions_served": st.column_config.NumberColumn("Regions Served", format="%d"),
    },
)

st.divider()

# ---- 6. Customer RFM Segmentation ----
st.header("Customer RFM Segmentation")

seg_summary_df = db.run_query("rfm_segment_summary", con)

seg_col1, seg_col2 = st.columns(2, gap="large")
with seg_col1:
    fig_pie = px.pie(
        seg_summary_df,
        names="segment",
        values="customer_count",
        color="segment",
        color_discrete_map=SEGMENT_COLORS,
        hole=0.45,
        title="Customers by RFM Segment",
    )
    fig_pie.update_traces(
        textposition="inside",
        textinfo="percent",
        hovertemplate="<b>%{label}</b><br>Customers: %{value:,}<br>Share: %{percent}<extra></extra>",
    )
    fig_pie.update_layout(
        **CHART_LAYOUT,
        height=380,
        uniformtext_minsize=11,
        uniformtext_mode="hide",
        legend=dict(orientation="h", yanchor="top", y=-0.05, xanchor="center", x=0.5, title=None),
    )
    st.plotly_chart(fig_pie, width="stretch")

with seg_col2:
    fig_rev = px.bar(
        seg_summary_df,
        x="segment",
        y="total_revenue",
        color="segment",
        color_discrete_map=SEGMENT_COLORS,
        text="total_revenue",
        title="Revenue by RFM Segment",
        labels={"total_revenue": "Total Revenue ($)", "segment": "RFM Segment"},
    )
    fig_rev.update_traces(
        texttemplate="$%{text:.3s}",
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Total Revenue: $%{y:,.2f}<extra></extra>",
    )
    fig_rev.update_layout(
        **CHART_LAYOUT,
        height=380,
        showlegend=False,
        xaxis_title=None,
        yaxis=dict(
            range=[0, seg_summary_df["total_revenue"].max() * 1.15],
            tickprefix="$",
            showgrid=True,
        ),
    )
    st.plotly_chart(fig_rev, width="stretch")

st.divider()

# ---- 7. Late Shipment Explorer ----
st.header("Late Shipment Explorer")
st.caption(f"Showing up to 200 late-delivery records · Selected category: **{selected_category}**")

filtered_df = db.run_query("filtered_late_shipments", con, category=category_param)
st.dataframe(
    filtered_df,
    hide_index=True,
    width="stretch",
    column_config={
        "order_id": st.column_config.NumberColumn("Order ID", format="%d"),
        "category": st.column_config.TextColumn("Category"),
        "region": st.column_config.TextColumn("Region"),
        "shipping_mode": st.column_config.TextColumn("Shipping Mode"),
        "days_actual": st.column_config.NumberColumn("Actual Days", format="%d"),
        "days_scheduled": st.column_config.NumberColumn("Scheduled Days", format="%d"),
        "late_delivery_risk": st.column_config.NumberColumn("Late Risk", format="%d"),
        "sales": st.column_config.NumberColumn("Sales ($)", format="$%.2f"),
    },
)
