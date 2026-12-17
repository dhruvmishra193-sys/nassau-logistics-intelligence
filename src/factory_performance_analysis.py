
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

# Map factories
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
# Factory performance summary
factory_performance = (
    df.groupby("Factory")
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Customers=("Customer ID", "nunique"),
        Unique_Products=("Product Name", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
)

# Average sales per unique order
factory_performance["Average_Sales_per_Order"] = (
    factory_performance["Total_Sales"]
    / factory_performance["Unique_Orders"]
)

# Sort by total sales
factory_performance = factory_performance.sort_values(
    "Total_Sales", ascending=False
)

# Save results
OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "factory_performance_summary.csv"
)

factory_performance.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\n========== FACTORY PERFORMANCE ==========")
print(factory_performance.to_string(index=False))

print("\nHighest Sales Factory:")
print(factory_performance.iloc[0]["Factory"])

print("\nSaved:", OUTPUT_FILE)
print("=========================================")
