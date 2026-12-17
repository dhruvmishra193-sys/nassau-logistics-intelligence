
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

# Check missing country values
missing_countries = df["Country/Region"].isna().sum()

# Country-wise summary
country_summary = (
    df.groupby("Country/Region")
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Customers=("Customer ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

# Save country summary
OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "country_geographic_summary.csv"
)

country_summary.to_csv(OUTPUT_FILE, index=False)

# Display results
print("\n========== COUNTRY GEOGRAPHIC VALIDATION ==========")

print("\nTotal Countries:", df["Country/Region"].nunique())
print("Missing Country Values:", missing_countries)

print("\nCountry-wise Summary:")
print(country_summary.to_string(index=False))

print("\nSaved:", OUTPUT_FILE)
print("===================================================")
