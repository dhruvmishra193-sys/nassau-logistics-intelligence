
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "audit_dataset_with_parsed_dates.csv"
)

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

df = pd.read_csv(DATA_FILE)

print("Dataset Loaded Successfully")
print("Total Records:", len(df))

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

# Assign factory to each product
df["Factory"] = df["Product Name"].map(factory_mapping)

# Validate mapping
if df["Factory"].isna().any():
    missing = df.loc[
        df["Factory"].isna(), "Product Name"
    ].unique()
    raise ValueError(f"Unmapped products found: {missing}")

# Factory and state performance
factory_state_summary = (
    df.groupby(["Factory", "Country/Region", "State/Province"])
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Customers=("Customer ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
)

# Calculate gross profit margin
factory_state_summary["Gross_Profit_Margin_Percent"] = (
    factory_state_summary["Total_Gross_Profit"]
    / factory_state_summary["Total_Sales"]
    * 100
)

# Sort by sales
factory_state_summary = factory_state_summary.sort_values(
    "Total_Sales",
    ascending=False
)

# Save output
OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "factory_state_summary.csv"
)

factory_state_summary.to_csv(OUTPUT_FILE, index=False)

print("\n========== FACTORY-STATE ANALYSIS ==========")

print("Total Factory-State Combinations:", len(factory_state_summary))

print("\nTop 10 Factory-State Combinations by Sales:")
print(factory_state_summary.head(10).to_string(index=False))

print("\nTop 10 by Gross Profit:")
print(
    factory_state_summary.sort_values(
        "Total_Gross_Profit", ascending=False
    ).head(10).to_string(index=False)
)

print("\nSaved:", OUTPUT_FILE)
print("============================================")
