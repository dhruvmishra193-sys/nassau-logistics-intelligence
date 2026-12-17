
from pathlib import Path
import pandas as pd
import plotly.express as px

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "us_state_summary.csv"
)

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

df = pd.read_csv(DATA_FILE)

print("Dataset Loaded Successfully")
print("Total State Records:", len(df))

# Exclude District of Columbia from the 50-state map
df = df[
    df["State/Province"] != "District of Columbia"
].copy()

# State name to abbreviation mapping
state_codes = {
    "Alabama": "AL", "Alaska": "AK",
    "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO",
    "Connecticut": "CT", "Delaware": "DE",
    "Florida": "FL", "Georgia": "GA",
    "Hawaii": "HI", "Idaho": "ID",
    "Illinois": "IL", "Indiana": "IN",
    "Iowa": "IA", "Kansas": "KS",
    "Kentucky": "KY", "Louisiana": "LA",
    "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI",
    "Minnesota": "MN", "Mississippi": "MS",
    "Missouri": "MO", "Montana": "MT",
    "Nebraska": "NE", "Nevada": "NV",
    "New Hampshire": "NH", "New Jersey": "NJ",
    "New Mexico": "NM", "New York": "NY",
    "North Carolina": "NC", "North Dakota": "ND",
    "Ohio": "OH", "Oklahoma": "OK",
    "Oregon": "OR", "Pennsylvania": "PA",
    "Rhode Island": "RI", "South Carolina": "SC",
    "South Dakota": "SD", "Tennessee": "TN",
    "Texas": "TX", "Utah": "UT",
    "Vermont": "VT", "Virginia": "VA",
    "Washington": "WA", "West Virginia": "WV",
    "Wisconsin": "WI", "Wyoming": "WY"
}

df["State_Code"] = df["State/Province"].map(state_codes)

# Validate state mapping
if df["State_Code"].isna().any():
    raise ValueError("Some state names could not be mapped.")

# Create interactive map
fig = px.choropleth(
    df,
    locations="State_Code",
    locationmode="USA-states",
    color="Total_Sales",
    scope="usa",
    hover_name="State/Province",
    hover_data={
        "Total_Sales": ":$,.2f",
        "Unique_Orders": True,
        "Unique_Customers": True,
        "Total_Units": True,
        "State_Code": False
    },
    color_continuous_scale="Blues",
    title="Nassau Candy Distributor - US State Sales Analysis"
)

fig.update_layout(
    geo=dict(
        showlakes=True,
        lakecolor="white"
    ),
    margin=dict(l=10, r=10, t=60, b=10)
)

# Save interactive map
OUTPUT_FILE = (
    PROJECT_ROOT
    / "reports"
    / "us_state_sales_map.html"
)

fig.write_html(OUTPUT_FILE)

print("\n========== US STATE SALES MAP ==========")
print("States mapped:", len(df))
print("Map saved:", OUTPUT_FILE)
print("========================================")

fig.show()
