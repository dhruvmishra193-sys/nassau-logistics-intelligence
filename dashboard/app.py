
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ==================================================
# PROJECT CONFIGURATION
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"

st.set_page_config(
    page_title="Nassau Logistics Intelligence",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CUSTOM STYLING
# ==================================================

st.markdown(
    """
    <style>
    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e5eaf0;
    }

    h1, h2, h3 {
        color: #17324d;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# DATA LOADING
# ==================================================

@st.cache_data
def load_data():

    files = {
        "audit": "audit_dataset_with_parsed_dates.csv",
        "factory": "factory_performance_summary.csv",
        "product": "product_performance_summary.csv",
        "profit": "profit_margin_summary.csv",
        "region": "regional_sales_summary.csv",
        "state": "state_sales_summary.csv",
        "route": "factory_customer_route_summary.csv"
    }

    datasets = {}

    for key, filename in files.items():

        file_path = DATA_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Required dataset not found: {file_path}"
            )

        datasets[key] = pd.read_csv(file_path)

    return datasets


try:
    data = load_data()

except Exception as error:
    st.error(f"Dashboard data loading failed: {error}")
    st.stop()


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("📦 Nassau Intelligence")

st.sidebar.caption(
    "Factory-to-Customer Analytics Platform"
)

st.sidebar.divider()

st.sidebar.subheader("Dashboard Navigation")

selected_page = st.sidebar.radio(
    "Select Analysis",
    [
        "Executive Overview",
        "Factory Performance",
        "Product Analytics",
        "Regional & State Analytics",
        "Customer Route Analysis"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Analytical scope: United States and Canada"
)


# ==================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ==================================================

if selected_page == "Executive Overview":

    df = data["audit"].copy()

    st.title("Nassau Logistics Intelligence")

    st.markdown("### Executive Overview")

    st.caption(
        "Business performance and geographic analytics "
        "for Nassau Candy Distributor."
    )

    st.divider()

    # FILTERS

    col1, col2, col3 = st.columns(3)

    countries = sorted(
        df["Country/Region"].dropna().unique()
    )

    factories = sorted(
        data["factory"]["Factory"].dropna().unique()
    )

    regions = sorted(
        df["Region"].dropna().unique()
    )

    with col1:
        selected_countries = st.multiselect(
            "Country",
            countries,
            default=countries
        )

    with col2:
        selected_factories = st.multiselect(
            "Factory",
            factories,
            default=factories
        )

    with col3:
        selected_regions = st.multiselect(
            "Region",
            regions,
            default=regions
        )

    # FILTER DATA

    filtered = df[
        df["Country/Region"].isin(selected_countries)
        & df["Region"].isin(selected_regions)
    ].copy()

    product_mapping = (
        data["product"]
        .drop_duplicates("Product Name")
        .set_index("Product Name")["Factory"]
    )

    filtered["Factory"] = (
        filtered["Product Name"].map(product_mapping)
    )

    filtered = filtered[
        filtered["Factory"].isin(selected_factories)
    ]

    if filtered.empty:

        st.warning(
            "No records match the selected filters."
        )

        st.stop()

    # KPI CALCULATIONS

    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Gross Profit"].sum()
    total_cost = filtered["Cost"].sum()
    total_units = filtered["Units"].sum()

    total_orders = filtered["Order ID"].nunique()
    total_customers = filtered["Customer ID"].nunique()

    gross_margin = (
        total_profit / total_sales * 100
        if total_sales else 0
    )

    # KPI DISPLAY

    st.subheader("Business Performance")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Sales", f"${total_sales:,.2f}")
    c2.metric("Gross Profit", f"${total_profit:,.2f}")
    c3.metric("Unique Orders", f"{total_orders:,}")
    c4.metric("Unique Customers", f"{total_customers:,}")

    c5, c6, c7 = st.columns(3)

    c5.metric("Total Units", f"{total_units:,}")
    c6.metric("Gross Profit Margin", f"{gross_margin:.2f}%")
    c7.metric("Total Cost", f"${total_cost:,.2f}")

    st.divider()

    # COUNTRY SALES

    st.subheader("Geographic Performance")

    country_summary = (
        filtered.groupby("Country/Region", as_index=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Gross_Profit=("Gross Profit", "sum")
        )
    )

    country_fig = px.bar(
        country_summary,
        x="Country/Region",
        y="Total_Sales",
        color="Country/Region",
        title="Sales by Country",
        text_auto=".2s"
    )

    country_fig.update_layout(
        showlegend=False,
        height=400
    )

    st.plotly_chart(
        country_fig,
        use_container_width=True
    )

    # FACTORY SALES

    st.subheader("Factory Performance")

    factory_summary = (
        filtered.groupby("Factory", as_index=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Gross_Profit=("Gross Profit", "sum")
        )
        .sort_values("Total_Sales", ascending=False)
    )

    factory_fig = px.bar(
        factory_summary,
        x="Factory",
        y="Total_Sales",
        color="Factory",
        title="Factory-wise Sales Performance",
        text_auto=".2s"
    )

    factory_fig.update_layout(
        showlegend=False,
        height=450
    )

    st.plotly_chart(
        factory_fig,
        use_container_width=True
    )

    # REGIONAL SALES

    st.subheader("Regional Sales Distribution")

    regional_summary = (
        filtered.groupby("Region", as_index=False)
        .agg(Total_Sales=("Sales", "sum"))
        .sort_values("Total_Sales", ascending=False)
    )

    region_fig = px.pie(
        regional_summary,
        names="Region",
        values="Total_Sales",
        hole=0.45,
        title="Sales Contribution by Region"
    )

    st.plotly_chart(
        region_fig,
        use_container_width=True
    )

    # SUMMARY TABLE

    st.divider()

    st.subheader("Executive Data Summary")

    st.dataframe(
        factory_summary,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Source: Audited dataset and validated factory mapping."
    )

    st.info(
        "Shipping lead-time and delivery-efficiency metrics "
        "are excluded because the source dataset contains "
        "unresolved shipping-date anomalies."
    )


# ==================================================
# PAGE 2: FACTORY PERFORMANCE
# ==================================================

elif selected_page == "Factory Performance":

    df = data["factory"].copy()

    margin_df = data["profit"].copy()

    st.title("Factory Performance Analysis")

    st.caption(
        "Financial and operational performance "
        "across all five manufacturing factories."
    )

    st.divider()

    # FACTORY KPIs

    total_sales = df["Total_Sales"].sum()
    total_profit = df["Total_Gross_Profit"].sum()
    total_cost = df["Total_Cost"].sum()
    total_units = df["Total_Units"].sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Sales", f"${total_sales:,.2f}")
    c2.metric("Gross Profit", f"${total_profit:,.2f}")
    c3.metric("Total Cost", f"${total_cost:,.2f}")

    c4, c5 = st.columns(2)

    c4.metric("Total Units", f"{total_units:,}")
    c5.metric(
        "Overall Gross Profit Margin",
        f"{(total_profit / total_sales * 100):.2f}%"
    )

    st.divider()

    # FACTORY SALES CHART

    st.subheader("Factory-wise Sales Performance")

    sales_fig = px.bar(
        df.sort_values("Total_Sales", ascending=False),
        x="Factory",
        y="Total_Sales",
        color="Factory",
        text_auto=".2s",
        title="Total Sales by Factory"
    )

    sales_fig.update_layout(
        showlegend=False,
        height=450
    )

    st.plotly_chart(
        sales_fig,
        use_container_width=True
    )

    # FACTORY PROFIT CHART

    st.subheader("Factory-wise Gross Profit")

    profit_fig = px.bar(
        df.sort_values("Total_Gross_Profit", ascending=False),
        x="Factory",
        y="Total_Gross_Profit",
        color="Factory",
        text_auto=".2s",
        title="Gross Profit by Factory"
    )

    profit_fig.update_layout(
        showlegend=False,
        height=450
    )

    st.plotly_chart(
        profit_fig,
        use_container_width=True
    )

    # PROFIT MARGIN CHART

    st.subheader("Factory-wise Profit Margin")

    margin_fig = px.bar(
        margin_df.sort_values(
            "Gross_Profit_Margin_Percent",
            ascending=False
        ),
        x="Factory",
        y="Gross_Profit_Margin_Percent",
        color="Factory",
        text_auto=".2f",
        title="Gross Profit Margin by Factory"
    )

    margin_fig.update_layout(
        showlegend=False,
        height=450,
        yaxis_title="Gross Profit Margin (%)"
    )

    st.plotly_chart(
        margin_fig,
        use_container_width=True
    )

    # FACTORY DATA TABLE

    st.divider()

    st.subheader("Factory Performance Details")

    st.dataframe(
        df.sort_values(
            "Total_Sales",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Factory-level unique orders may overlap when one order "
        "contains products from multiple factories."
    )


# ==================================================
# REMAINING PAGES: TEMPORARY PLACEHOLDERS
# ==================================================


elif selected_page == "Product Analytics":

    df = data["product"].copy()

    st.title("Product Analytics")

    st.caption(
        "Product-level sales, profitability and operational "
        "performance across Nassau Candy Distributor."
    )

    st.divider()

    # PRODUCT KPIs

    total_products = df["Product Name"].nunique()
    total_sales = df["Total_Sales"].sum()
    total_profit = df["Total_Gross_Profit"].sum()
    total_units = df["Total_Units_Sold"].sum()

    overall_margin = (
        total_profit / total_sales * 100
        if total_sales else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Products", f"{total_products:,}")
    c2.metric("Total Sales", f"${total_sales:,.2f}")
    c3.metric("Gross Profit", f"${total_profit:,.2f}")
    c4.metric("Units Sold", f"{total_units:,}")

    st.metric(
        "Overall Gross Profit Margin",
        f"{overall_margin:.2f}%"
    )

    st.divider()

    # PRODUCT FILTER

    factories = sorted(df["Factory"].dropna().unique())

    selected_factories = st.multiselect(
        "Select Factory",
        factories,
        default=factories
    )

    filtered = df[
        df["Factory"].isin(selected_factories)
    ].copy()

    if filtered.empty:

        st.warning("No products match the selected factory.")

        st.stop()

    # SALES CHART

    st.subheader("Product-wise Sales Performance")

    sales_fig = px.bar(
        filtered.sort_values("Total_Sales", ascending=False),
        x="Product Name",
        y="Total_Sales",
        color="Factory",
        title="Total Sales by Product",
        text_auto=".2s"
    )

    sales_fig.update_layout(
        height=550,
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        sales_fig,
        use_container_width=True
    )

    # PROFIT CHART

    st.subheader("Product-wise Gross Profit")

    profit_fig = px.bar(
        filtered.sort_values(
            "Total_Gross_Profit",
            ascending=False
        ),
        x="Product Name",
        y="Total_Gross_Profit",
        color="Factory",
        title="Gross Profit by Product",
        text_auto=".2s"
    )

    profit_fig.update_layout(
        height=550,
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        profit_fig,
        use_container_width=True
    )

    # UNITS CHART

    st.subheader("Product-wise Units Sold")

    units_fig = px.bar(
        filtered.sort_values(
            "Total_Units_Sold",
            ascending=False
        ),
        x="Product Name",
        y="Total_Units_Sold",
        color="Factory",
        title="Units Sold by Product",
        text_auto=".2s"
    )

    units_fig.update_layout(
        height=550,
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        units_fig,
        use_container_width=True
    )

    # MARGIN CHART

    st.subheader("Product-wise Gross Profit Margin")

    margin_fig = px.bar(
        filtered.sort_values(
            "Gross_Profit_Margin_Percent",
            ascending=False
        ),
        x="Product Name",
        y="Gross_Profit_Margin_Percent",
        color="Factory",
        title="Gross Profit Margin by Product",
        text_auto=".2f"
    )

    margin_fig.update_layout(
        height=550,
        xaxis_tickangle=-35,
        yaxis_title="Gross Profit Margin (%)"
    )

    st.plotly_chart(
        margin_fig,
        use_container_width=True
    )

    # DATA TABLE

    st.divider()

    st.subheader("Product Performance Details")

    st.dataframe(
        filtered.sort_values(
            "Total_Sales",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Product-level metrics are calculated from the validated "
        "15-product factory mapping."
    )



elif selected_page == "Regional & State Analytics":

    regional_df = data["region"].copy()
    state_df = data["state"].copy()

    st.title("Regional & State Analytics")

    st.caption(
        "Geographic business performance across regions "
        "and states/provinces."
    )

    st.divider()

    # REGION FILTER

    regions = sorted(
        regional_df["Region"].dropna().unique()
    )

    selected_regions = st.multiselect(
        "Select Region",
        regions,
        default=regions
    )

    filtered_regions = regional_df[
        regional_df["Region"].isin(selected_regions)
    ].copy()

    filtered_states = state_df[
        state_df["Region"].isin(selected_regions)
    ].copy()

    if filtered_regions.empty:

        st.warning("No regional data available for this selection.")
        st.stop()

    # REGIONAL KPIs

    total_sales = filtered_regions["Total_Sales"].sum()
    total_profit = filtered_regions["Total_Gross_Profit"].sum()
    total_units = filtered_regions["Total_Units"].sum()
    total_orders = filtered_regions["Unique_Orders"].sum()
    total_customers = filtered_regions["Unique_Customers"].sum()

    gross_margin = (
        total_profit / total_sales * 100
        if total_sales else 0
    )

    st.subheader("Regional Business Performance")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Sales", f"${total_sales:,.2f}")
    c2.metric("Gross Profit", f"${total_profit:,.2f}")
    c3.metric("Unique Orders", f"{total_orders:,}")

    c4, c5, c6 = st.columns(3)

    c4.metric("Unique Customers", f"{total_customers:,}")
    c5.metric("Total Units", f"{total_units:,}")
    c6.metric("Gross Profit Margin", f"{gross_margin:.2f}%")

    st.divider()

    # REGIONAL SALES CHART

    st.subheader("Region-wise Sales Performance")

    region_sales_fig = px.bar(
        filtered_regions.sort_values(
            "Total_Sales",
            ascending=False
        ),
        x="Region",
        y="Total_Sales",
        color="Region",
        text_auto=".2s",
        title="Total Sales by Region"
    )

    region_sales_fig.update_layout(
        showlegend=False,
        height=420
    )

    st.plotly_chart(
        region_sales_fig,
        use_container_width=True
    )

    # REGIONAL PROFIT CHART

    st.subheader("Region-wise Gross Profit")

    region_profit_fig = px.bar(
        filtered_regions.sort_values(
            "Total_Gross_Profit",
            ascending=False
        ),
        x="Region",
        y="Total_Gross_Profit",
        color="Region",
        text_auto=".2s",
        title="Gross Profit by Region"
    )

    region_profit_fig.update_layout(
        showlegend=False,
        height=420
    )

    st.plotly_chart(
        region_profit_fig,
        use_container_width=True
    )

    st.divider()

    # STATE SALES CHART

    st.subheader("State-wise Sales Performance")

    top_states = (
        filtered_states
        .sort_values("Total_Sales", ascending=False)
        .head(15)
    )

    state_sales_fig = px.bar(
        top_states,
        x="State/Province",
        y="Total_Sales",
        color="Region",
        text_auto=".2s",
        title="Top 15 States/Provinces by Sales"
    )

    state_sales_fig.update_layout(
        height=550,
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        state_sales_fig,
        use_container_width=True
    )

    # STATE PROFIT CHART

    st.subheader("State-wise Gross Profit")

    top_profit_states = (
        filtered_states
        .sort_values(
            "Total_Gross_Profit",
            ascending=False
        )
        .head(15)
    )

    state_profit_fig = px.bar(
        top_profit_states,
        x="State/Province",
        y="Total_Gross_Profit",
        color="Region",
        text_auto=".2s",
        title="Top 15 States/Provinces by Gross Profit"
    )

    state_profit_fig.update_layout(
        height=550,
        xaxis_tickangle=-35
    )

    st.plotly_chart(
        state_profit_fig,
        use_container_width=True
    )

    # REGIONAL DATA TABLE

    st.divider()

    st.subheader("Regional Performance Details")

    st.dataframe(
        filtered_regions.sort_values(
            "Total_Sales",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # STATE DATA TABLE

    st.subheader("State and Province Performance Details")

    st.dataframe(
        filtered_states.sort_values(
            "Total_Sales",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Source: Validated regional and state-level sales summaries. "
        "Shipping efficiency metrics are excluded due to unresolved "
        "source date anomalies."
    )



elif selected_page == "Customer Route Analysis":

    route_df = data["route"].copy()

    st.title("Customer Route Analysis")

    st.caption(
        "Factory-to-customer geographic route performance "
        "based on sales, gross profit and customer activity."
    )

    st.divider()

    # FILTERS

    col1, col2 = st.columns(2)

    factories = sorted(route_df["Factory"].dropna().unique())
    countries = sorted(route_df["Country/Region"].dropna().unique())

    with col1:
        selected_factories = st.multiselect(
            "Select Factory",
            factories,
            default=factories
        )

    with col2:
        selected_countries = st.multiselect(
            "Select Country",
            countries,
            default=countries
        )

    filtered_routes = route_df[
        route_df["Factory"].isin(selected_factories)
        & route_df["Country/Region"].isin(selected_countries)
    ].copy()

    if filtered_routes.empty:
        st.warning("No route data available for this selection.")
        st.stop()

    # ROUTE KPIs

    total_routes = len(filtered_routes)
    total_sales = filtered_routes["Total_Sales"].sum()
    total_profit = filtered_routes["Total_Gross_Profit"].sum()
    total_records = filtered_routes["Total_Records"].sum()

    st.subheader("Route Performance Overview")

    c1, c2 = st.columns(2)
    c1.metric("Factory-Customer Routes", f"{total_routes:,}")
    c2.metric("Total Records", f"{total_records:,}")

    c3, c4 = st.columns(2)
    c3.metric("Total Sales", f"${total_sales:,.2f}")
    c4.metric("Gross Profit", f"${total_profit:,.2f}")

    st.divider()

    # TOP ROUTES BY SALES

    st.subheader("Top 10 Factory-Customer Routes by Sales")

    top_routes = (
        filtered_routes
        .sort_values("Total_Sales", ascending=False)
        .head(10)
        .copy()
    )

    top_routes["Route"] = (
        top_routes["Factory"]
        + " → "
        + top_routes["City"]
        + ", "
        + top_routes["State/Province"]
        + " ("
        + top_routes["Country/Region"]
        + ")"
    )

    sales_fig = px.bar(
        top_routes.sort_values("Total_Sales"),
        x="Total_Sales",
        y="Route",
        orientation="h",
        color="Factory",
        text_auto=".2s",
        title="Top 10 Routes by Total Sales"
    )

    sales_fig.update_layout(height=600)

    st.plotly_chart(
        sales_fig,
        use_container_width=True
    )

    # TOP ROUTES BY PROFIT

    st.subheader("Top 10 Factory-Customer Routes by Gross Profit")

    top_profit_routes = (
        filtered_routes
        .sort_values("Total_Gross_Profit", ascending=False)
        .head(10)
        .copy()
    )

    top_profit_routes["Route"] = (
        top_profit_routes["Factory"]
        + " → "
        + top_profit_routes["City"]
        + ", "
        + top_profit_routes["State/Province"]
        + " ("
        + top_profit_routes["Country/Region"]
        + ")"
    )

    profit_fig = px.bar(
        top_profit_routes.sort_values("Total_Gross_Profit"),
        x="Total_Gross_Profit",
        y="Route",
        orientation="h",
        color="Factory",
        text_auto=".2s",
        title="Top 10 Routes by Gross Profit"
    )

    profit_fig.update_layout(height=600)

    st.plotly_chart(
        profit_fig,
        use_container_width=True
    )

    st.divider()

    # ROUTE DETAILS

    st.subheader("Factory-Customer Route Details")

    display_columns = [
        "Factory",
        "Country/Region",
        "State/Province",
        "City",
        "Total_Records",
        "Unique_Orders",
        "Unique_Customers",
        "Total_Sales",
        "Total_Gross_Profit"
    ]

    st.dataframe(
        filtered_routes
        .sort_values("Total_Sales", ascending=False)[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Source: Validated factory-customer route summary. "
        "Route-level order and customer counts may overlap across routes. "
        "Shipping efficiency metrics are excluded due to unresolved "
        "source date anomalies."
    )
