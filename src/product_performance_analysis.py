
from pathlib import Path
import pandas as pd

# Project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load dataset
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
# Product-wise performance
product_performance = (
    df.groupby(["Factory", "Product Name"])
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Customers=("Customer ID", "nunique"),
        Total_Units_Sold=("Units", "sum"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum")
    )
    .reset_index()
)

# Calculate gross profit margin
product_performance["Gross_Profit_Margin_Percent"] = (
    product_performance["Total_Gross_Profit"]
    / product_performance["Total_Sales"]
) * 100

# Sort by sales
product_performance = product_performance.sort_values(
    "Total_Sales", ascending=False
)

# Save output
OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "product_performance_summary.csv"
)

product_performance.to_csv(OUTPUT_FILE, index=False)

# Display top 10 products
print("\n========== PRODUCT PERFORMANCE ==========")

print("\nTop 10 Products by Sales:")
print(
    product_performance[
        ["Factory", "Product Name", "Total_Units_Sold",
         "Total_Sales", "Total_Gross_Profit",
         "Gross_Profit_Margin_Percent"]
    ].head(10).to_string(index=False)
)

print("\nHighest Sales Product:")
print(product_performance.iloc[0]["Product Name"])

print("\nSaved:", OUTPUT_FILE)
print("==========================================")
