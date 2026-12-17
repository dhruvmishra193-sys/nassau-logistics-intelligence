

from pathlib import Path
import pandas as pd
import plotly.express as px

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "factory_state_summary.csv"
)

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

df = pd.read_csv(DATA_FILE)

print("Dataset Loaded Successfully")
print("Total Factory-State Records:", len(df))

# Create unique geographic labels
df["Geography"] = (
    df["Country/Region"].astype(str)
    + " - "
    + df["State/Province"].astype(str)
)

# Sort geographies by total sales
geography_order = (
    df.groupby("Geography")["Total_Sales"]
    .sum()
    .sort_values(ascending=False)
    .index.tolist()
)

# Factory-wise sales comparison
sales_fig = px.bar(
    df,
    x="Geography",
    y="Total_Sales",
    color="Factory",
    barmode="group",
    category_orders={"Geography": geography_order},
    title="Factory-wise Geographic Sales Comparison",
    labels={
        "Geography": "Country - State/Province",
        "Total_Sales": "Total Sales ($)",
        "Factory": "Factory"
    },
    hover_data=[
        "Country/Region",
        "State/Province",
        "Unique_Orders",
        "Unique_Customers",
        "Total_Units",
        "Gross_Profit_Margin_Percent"
    ]
)

sales_fig.update_layout(
    xaxis_tickangle=-45,
    height=750,
    legend_title="Factory"
)

# Save sales chart
sales_output = (
    PROJECT_ROOT
    / "reports"
    / "factory_state_sales_comparison.html"
)

sales_fig.write_html(sales_output)

# Factory-wise gross profit comparison
profit_fig = px.bar(
    df,
    x="Geography",
    y="Total_Gross_Profit",
    color="Factory",
    barmode="group",
    category_orders={"Geography": geography_order},
    title="Factory-wise Geographic Gross Profit Comparison",
    labels={
        "Geography": "Country - State/Province",
        "Total_Gross_Profit": "Gross Profit ($)",
        "Factory": "Factory"
    },
    hover_data=[
        "Country/Region",
        "State/Province",
        "Unique_Orders",
        "Total_Sales",
        "Gross_Profit_Margin_Percent"
    ]
)

profit_fig.update_layout(
    xaxis_tickangle=-45,
    height=750,
    legend_title="Factory"
)

# Save profit chart
profit_output = (
    PROJECT_ROOT
    / "reports"
    / "factory_state_profit_comparison.html"
)

profit_fig.write_html(profit_output)

print("\n========== FACTORY-STATE VISUALIZATION ==========")
print("Factory-State Combinations:", len(df))
print("Unique Geographic Labels:", df["Geography"].nunique())
print("Sales Chart:", sales_output)
print("Profit Chart:", profit_output)
print("=================================================")

sales_fig.show()
profit_fig.show()
