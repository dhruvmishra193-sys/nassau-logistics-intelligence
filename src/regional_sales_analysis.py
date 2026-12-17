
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
# Validate geographic fields
if df["Region"].isna().any():
    raise ValueError("Missing Region values found.")

if df["State/Province"].isna().any():
    raise ValueError("Missing State/Province values found.")

print("Geographic Data Validation: PASSED")
print("Unique Regions:", df["Region"].nunique())
print("Unique States/Provinces:", df["State/Province"].nunique())

# Regional analysis
regional_summary = (
    df.groupby("Region")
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

# State-wise analysis
state_summary = (
    df.groupby(["Region", "State/Province"])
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

# Save regional summary
regional_output = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "regional_sales_summary.csv"
)

regional_summary.to_csv(regional_output, index=False)

# Save state summary
state_output = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "state_sales_summary.csv"
)

state_summary.to_csv(state_output, index=False)

# Display results
print("\n========== REGIONAL SALES ANALYSIS ==========")
print(regional_summary.to_string(index=False))

print("\n========== TOP 10 STATES BY SALES ==========")
print(state_summary.head(10).to_string(index=False))

print("\nHighest Sales Region:")
print(regional_summary.iloc[0]["Region"])

print("\nHighest Sales State:")
print(state_summary.iloc[0]["State/Province"])

print("\nSaved Regional Report:", regional_output)
print("Saved State Report:", state_output)

print("=============================================")
