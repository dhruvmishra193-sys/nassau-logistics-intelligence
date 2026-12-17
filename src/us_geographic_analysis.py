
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
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

df = pd.read_csv(DATA_FILE)

print("Dataset Loaded Successfully")
print("Total Source Records:", len(df))
# Filter United States records
us_df = df[
    df["Country/Region"] == "United States"
].copy()

# State-wise summary
state_summary = (
    us_df.groupby("State/Province")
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

# Save US-only dataset
us_output = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "us_only_dataset.csv"
)

us_df.to_csv(us_output, index=False)

# Save state summary
state_output = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "us_state_summary.csv"
)

state_summary.to_csv(state_output, index=False)

# Display results
print("\n========== US GEOGRAPHIC ANALYSIS ==========")

print("Total US Records:", len(us_df))
print("Unique US States:", us_df["State/Province"].nunique())
print("Unique US Orders:", us_df["Order ID"].nunique())

print("\nTop 10 States by Sales:")
print(state_summary.head(10).to_string(index=False))

print("\nSaved US Dataset:", us_output)
print("Saved State Summary:", state_output)

print("============================================")
