
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate original dataset
data_folder = PROJECT_ROOT / "data" / "raw"

candidates = [
    data_folder / "NCD_demo_source.tsv",
    data_folder / "NCD_demo_source.csv",
    data_folder / "Nassau Candy Distributor.csv"
]

DATA_FILE = next((p for p in candidates if p.exists()), None)

if DATA_FILE is None:
    raise FileNotFoundError(
        "Original dataset not found in data/raw folder."
    )

# Read CSV or TSV automatically
df = pd.read_csv(DATA_FILE, sep=None, engine="python")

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

# Validate required columns
required_columns = ["Product Name", "Order ID"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# Apply factory mapping
df["Factory"] = df["Product Name"].map(factory_mapping)

# Validation summary
total_products = df["Product Name"].nunique()
mapped_products = df.loc[
    df["Factory"].notna(), "Product Name"
].nunique()

unmapped_products = sorted(
    df.loc[df["Factory"].isna(), "Product Name"].unique()
)

# Factory-wise records and orders
factory_summary = (
    df.groupby("Factory", dropna=False)
    .agg(
        Total_Records=("Order ID", "size"),
        Unique_Orders=("Order ID", "nunique"),
        Unique_Products=("Product Name", "nunique")
    )
    .reset_index()
)

# Check whether any order is linked to multiple factories
order_factory_counts = df.groupby("Order ID")["Factory"].nunique()
multi_factory_orders = (order_factory_counts > 1).sum()

print("\n========== FACTORY MAPPING VALIDATION ==========")

print(f"\nTotal unique products: {total_products}")
print(f"Mapped unique products: {mapped_products}")
print(f"Unmapped unique products: {len(unmapped_products)}")

print("\nUnmapped Products:")
print(unmapped_products if unmapped_products else "None")

print("\nFactory-wise Summary:")
print(factory_summary.to_string(index=False))

print("\nOrders linked to multiple factories:", multi_factory_orders)

print("\n================================================")
