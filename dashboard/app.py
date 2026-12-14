import streamlit as st
import pandas as pd
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.database import get_sales_data

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartStock Dashboard",
    page_icon="📦",
    layout="wide"
)

# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"
DASHBOARD_DIR = BASE_DIR / "dashboard"


# ==========================================
# LOAD DATASETS
# ==========================================

@st.cache_data
def load_data():

    inventory = pd.read_csv(
        DATA_DIR / "reorder_recommendations.csv"
    )

    forecast = pd.read_csv(
        DATA_DIR / "sales_forecast.csv"
    )

    category = pd.read_csv(
        DASHBOARD_DIR / "category_summary.csv"
    )

    store = pd.read_csv(
        DASHBOARD_DIR / "store_summary.csv"
    )

    return inventory, forecast, category, store


try:
    inventory, forecast, category, store = load_data()

except FileNotFoundError as error:
    st.error(f"Dataset file not found: {error}")
    st.stop()


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("📦 SmartStock")

st.subheader(
    "Retail Demand Forecasting & Inventory Optimization"
)

st.markdown(
    "An intelligent system for retail sales forecasting, "
    "demand analysis and inventory planning."
)

st.divider()


# ==========================================
# BUSINESS OVERVIEW
# ==========================================

st.header("📊 Business Overview")

total_stores = inventory["store_nbr"].nunique()

total_products = inventory["family"].nunique()

total_demand = inventory["total_forecast_demand"].sum()

total_stock = inventory["recommended_inventory"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Stores", f"{total_stores:,}")

col2.metric("Product Families", f"{total_products:,}")

col3.metric("Forecast Demand", f"{total_demand:,.0f}")

col4.metric("Recommended Stock", f"{total_stock:,.0f}")

st.divider()


# ==========================================
# DEMAND CATEGORY ANALYSIS
# ==========================================

st.header("📈 Demand Category Analysis")

st.bar_chart(
    category.set_index("demand_category")["product_count"]
)


# ==========================================
# STORE-WISE INVENTORY ANALYSIS
# ==========================================

st.header("🏬 Store-wise Inventory Analysis")

st.bar_chart(
    store.set_index("store_nbr")[
        ["total_demand", "recommended_stock"]
    ]
)


# ==========================================
# TOP 10 PRODUCT FAMILIES
# ==========================================

st.header("🏆 Top 10 Product Families by Forecast Demand")

top_products = (
    inventory.groupby("family")["total_forecast_demand"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

st.bar_chart(
    top_products.set_index("family")["total_forecast_demand"],
    horizontal=True
)


# ==========================================
# TOP 10 STORES
# ==========================================

st.header("🏬 Top 10 Stores by Forecast Demand")

top_stores = (
    inventory.groupby("store_nbr")["total_forecast_demand"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

st.bar_chart(
    top_stores.set_index("store_nbr")["total_forecast_demand"],
    horizontal=True
)

st.divider()


# ==========================================
# INTERACTIVE INVENTORY FILTERS
# ==========================================

st.header("📦 Inventory Recommendations")

col1, col2, col3 = st.columns(3)

with col1:
    selected_store = st.selectbox(
        "Select Store",
        ["All Stores"] + sorted(
            inventory["store_nbr"].dropna().unique().tolist()
        )
    )

with col2:
    selected_family = st.selectbox(
        "Select Product Family",
        ["All Families"] + sorted(
            inventory["family"].dropna().unique().tolist()
        )
    )

with col3:
    selected_category = st.selectbox(
        "Select Demand Category",
        ["All Categories"] + sorted(
            inventory["demand_category"].dropna().unique().tolist()
        )
    )


# ==========================================
# APPLY FILTERS
# ==========================================

filtered_inventory = inventory.copy()

if selected_store != "All Stores":
    filtered_inventory = filtered_inventory[
        filtered_inventory["store_nbr"] == selected_store
    ]

if selected_family != "All Families":
    filtered_inventory = filtered_inventory[
        filtered_inventory["family"] == selected_family
    ]

if selected_category != "All Categories":
    filtered_inventory = filtered_inventory[
        filtered_inventory["demand_category"] == selected_category
    ]


# ==========================================
# DYNAMIC KPI METRICS
# ==========================================

st.subheader("Filtered Inventory Overview")

col1, col2, col3 = st.columns(3)

filtered_demand = filtered_inventory[
    "total_forecast_demand"
].sum()

filtered_stock = filtered_inventory[
    "recommended_inventory"
].sum()

filtered_reorder = filtered_inventory[
    "reorder_point"
].sum()

col1.metric(
    "Filtered Forecast Demand",
    f"{filtered_demand:,.0f}"
)

col2.metric(
    "Filtered Recommended Stock",
    f"{filtered_stock:,.0f}"
)

col3.metric(
    "Total Reorder Point",
    f"{filtered_reorder:,.0f}"
)


# ==========================================
# INVENTORY DETAILS TABLE
# ==========================================

st.subheader("Inventory Details")

display_columns = [
    "store_nbr",
    "family",
    "total_forecast_demand",
    "average_daily_demand",
    "recommended_inventory",
    "demand_category",
    "safety_stock",
    "reorder_point"
]

st.dataframe(
    filtered_inventory[display_columns],
    use_container_width=True,
    hide_index=True
)

st.write("Filtered Records:", len(filtered_inventory))


# ==========================================
# DOWNLOAD INVENTORY REPORT
# ==========================================

st.subheader("📥 Download Inventory Report")

csv_data = filtered_inventory.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Inventory CSV",
    data=csv_data,
    file_name="smartstock_inventory_report.csv",
    mime="text/csv"
)


st.divider()


# ==========================================
# SALES FORECAST PREVIEW
# ==========================================

st.header("🔮 Sales Forecast Preview")

st.dataframe(
    forecast.head(20),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.success(
    "SmartStock Dashboard Loaded Successfully!"
)

st.caption(
    "SmartStock | Retail Demand Forecasting & Inventory Optimization"
)
# --------------------------------
# MYSQL SALES DATA
# --------------------------------

# --------------------------------
# MYSQL SALES DATA
# --------------------------------

st.divider()
st.header("Live MySQL Sales Data")

try:
    sales_data = get_sales_data()

    st.metric("Total Sales Records", len(sales_data))
    st.metric("Total Units Sold", int(sales_data["units_sold"].sum()))

    st.dataframe(sales_data, use_container_width=True)

    st.subheader("Store-wise Sales Analysis")
    store_sales = sales_data.groupby("store_name")["units_sold"].sum()
    st.bar_chart(store_sales)

    st.subheader("Category-wise Sales Analysis")
    category_sales = sales_data.groupby("category")["units_sold"].sum()
    st.bar_chart(category_sales)

    st.subheader("Daily Sales Trend")
    sales_data["sales_date"] = pd.to_datetime(sales_data["sales_date"])
    daily_sales = sales_data.groupby("sales_date")["units_sold"].sum()
    st.line_chart(daily_sales)

except Exception:
    st.warning(
        "Live MySQL data is unavailable. "
        "The forecasting and inventory dashboard is still available."
    )