
from pathlib import Path
import pandas as pd

# Project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load processed dataset
DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "audit_dataset_with_parsed_dates.csv"
)

if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

df = pd.read_csv(DATA_FILE)

# Product-to-factory mapping
factory_mapping = {
    "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts",
    "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
    "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",
    "Wonka Bar - Milk Chocolate": "Wicked Choccy's",
    "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",
    "Laffy Taffy": "Sugar Shack",
    "SweeTARTS": "Sugar Shack",
    "Nerds": "Sugar Shack",
    "Fun Dip": "Sugar Shack",
    "Fizzy Lifting Drinks": "Sugar Shack",
    "Everlasting Gobstopper": "Secret Factory",
    "Lickable Wallpaper": "Secret Factory",
    "Wonka Gum": "Secret Factory",
    "Hair Toffee": "The Other Factory",
    "Kazookles": "The Other Factory"
}

df["Factory"] = df["Product Name"].map(factory_mapping)

# Validate product-to-factory mapping
unmapped_products = df.loc[
    df["Factory"].isna(), "Product Name"
].dropna().unique()

if len(unmapped_products) > 0:
    raise ValueError(
        f"Unmapped products found: {list(unmapped_products)}"
    )

print("Factory Mapping Validation: PASSED")
print("Unique Products:", df["Product Name"].nunique())
print("Mapped Records:", df["Factory"].notna().sum())
print("Unmapped Products:", len(unmapped_products))

# Calculate factory-wise financial performance
profit_analysis = (
    df.groupby("Factory")
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
)

# Calculate gross profit margin
profit_analysis["Gross_Profit_Margin_Percent"] = (
    profit_analysis["Total_Gross_Profit"]
    / profit_analysis["Total_Sales"]
) * 100

# Calculate cost percentage
profit_analysis["Cost_Percentage"] = (
    profit_analysis["Total_Cost"]
    / profit_analysis["Total_Sales"]
) * 100

# Calculate average gross profit per unique order
profit_analysis["Average_Gross_Profit_per_Order"] = (
    profit_analysis["Total_Gross_Profit"]
    / profit_analysis["Unique_Orders"]
)

# Sort by gross profit margin
profit_analysis = profit_analysis.sort_values(
    "Gross_Profit_Margin_Percent",
    ascending=False
)

# Save output
OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "profit_margin_summary.csv"
)

profit_analysis.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\n========== PROFIT MARGIN ANALYSIS ==========")

print(
    profit_analysis[
        [
            "Factory",
            "Total_Sales",
            "Total_Gross_Profit",
            "Total_Cost",
            "Gross_Profit_Margin_Percent",
            "Cost_Percentage",
            "Average_Gross_Profit_per_Order"
        ]
    ].to_string(index=False)
)

print("\nHighest Gross Profit Margin Factory:")
print(profit_analysis.iloc[0]["Factory"])

print("\nSaved:", OUTPUT_FILE)
print("=============================================")
