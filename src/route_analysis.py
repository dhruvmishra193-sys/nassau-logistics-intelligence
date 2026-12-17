
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load processed dataset
DATA_FILE = PROJECT_ROOT / "data" / "processed" / "audit_dataset_with_parsed_dates.csv"

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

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
print("Mapped Products:", df["Factory"].notna().sum())
print("Unmapped Products:", len(unmapped_products))

# Create factory-to-customer route summary
route_summary = (
    df.groupby(
    ["Factory", "Country/Region", "State/Province", "City"],
    dropna=False
)

    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Customers=("Customer ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

# Save route analysis
OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" /
    "factory_customer_route_summary.csv"
)

route_summary.to_csv(OUTPUT_FILE, index=False)

print("\n========== ROUTE ANALYSIS ==========")
print("Total Factory-Customer Routes:", len(route_summary))
print("\nTop 10 Routes by Sales:")
print(route_summary.head(10).to_string(index=False))
print("\nSaved:", OUTPUT_FILE)
print("====================================")
