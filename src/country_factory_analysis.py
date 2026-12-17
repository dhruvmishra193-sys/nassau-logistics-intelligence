
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load audited dataset
DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "audit_dataset_with_parsed_dates.csv"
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

# Assign factory
df["Factory"] = df["Product Name"].map(factory_mapping)

# Validate product mapping
if df["Factory"].isna().any():
    missing = df.loc[
        df["Factory"].isna(), "Product Name"
    ].unique()
    raise ValueError(f"Unmapped products found: {missing}")

# Country-wise factory performance
country_factory_summary = (
    df.groupby(["Country/Region", "Factory"])
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Customers=("Customer ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Units=("Units", "sum"),
        Average_Shipping_Lead_Time=("Shipping Lead Time (Days)", "mean")
    )
    .reset_index()
)

# Calculate gross profit margin
country_factory_summary["Gross_Profit_Margin_Percent"] = (
    country_factory_summary["Total_Gross_Profit"]
    / country_factory_summary["Total_Sales"]
    * 100
)

# Round calculated metrics
country_factory_summary["Average_Shipping_Lead_Time"] = (
    country_factory_summary["Average_Shipping_Lead_Time"].round(2)
)

country_factory_summary["Gross_Profit_Margin_Percent"] = (
    country_factory_summary["Gross_Profit_Margin_Percent"].round(2)
)

# Sort results
country_factory_summary = country_factory_summary.sort_values(
    ["Country/Region", "Total_Sales"],
    ascending=[True, False]
)

# Save output
OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "country_factory_summary.csv"
)

country_factory_summary.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\n========== COUNTRY-WISE FACTORY ANALYSIS ==========")

print("\nCountry and Factory Performance:")
print(country_factory_summary.to_string(index=False))

print("\nTotal Records:", country_factory_summary["Total_Records"].sum())
print("Total Sales:", round(country_factory_summary["Total_Sales"].sum(), 2))
print("Total Gross Profit:", round(country_factory_summary["Total_Gross_Profit"].sum(), 2))
print("Total Units:", country_factory_summary["Total_Units"].sum())

print("\nSaved:", OUTPUT_FILE)
print("===================================================")
