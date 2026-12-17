
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Original dataset location
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "NCD_demo_source.tsv"

# Load original dataset
df = pd.read_csv(DATA_FILE, sep="\t")

# Parse dates using day-first format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], dayfirst=True, errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], dayfirst=True, errors="coerce"
)

# Calculate date differences
df["Lead Time Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("\n========== DATE INVESTIGATION ==========")

print("\nOrder Date Range:")
print(df["Order Date"].min(), "to", df["Order Date"].max())

print("\nShip Date Range:")
print(df["Ship Date"].min(), "to", df["Ship Date"].max())

print("\nLead Time Summary:")
print(df["Lead Time Days"].describe())

print("\nDate Validation:")
print("Missing Order Dates:", df["Order Date"].isna().sum())
print("Missing Ship Dates:", df["Ship Date"].isna().sum())
print("Negative Lead Times:", (df["Lead Time Days"] < 0).sum())
print("Zero Lead Times:", (df["Lead Time Days"] == 0).sum())

print("\nOrder Date Year Distribution:")
print(df["Order Date"].dt.year.value_counts().sort_index())

print("\nShip Date Year Distribution:")
print(df["Ship Date"].dt.year.value_counts().sort_index())

print("\n========================================")
