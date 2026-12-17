
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "us_only_dataset.csv"
)

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

df = pd.read_csv(DATA_FILE)

print("Dataset Loaded Successfully")
print("Total US Records:", len(df))
# Official list of 50 US states
official_states = {
    "Alabama", "Alaska", "Arizona", "Arkansas",
    "California", "Colorado", "Connecticut", "Delaware",
    "Florida", "Georgia", "Hawaii", "Idaho",
    "Illinois", "Indiana", "Iowa", "Kansas",
    "Kentucky", "Louisiana", "Maine", "Maryland",
    "Massachusetts", "Michigan", "Minnesota", "Mississippi",
    "Missouri", "Montana", "Nebraska", "Nevada",
    "New Hampshire", "New Jersey", "New Mexico", "New York",
    "North Carolina", "North Dakota", "Ohio", "Oklahoma",
    "Oregon", "Pennsylvania", "Rhode Island", "South Carolina",
    "South Dakota", "Tennessee", "Texas", "Utah",
    "Vermont", "Virginia", "Washington", "West Virginia",
    "Wisconsin", "Wyoming"
}

# Clean state names for comparison
actual_states = set(
    df["State/Province"]
    .dropna()
    .astype(str)
    .str.strip()
    .unique()
)

missing_states = sorted(official_states - actual_states)
unexpected_values = sorted(actual_states - official_states)

print("\n========== STATE COVERAGE VALIDATION ==========")

print("Official US States:", len(official_states))
print("States Found in Dataset:", len(actual_states))

print("\nMissing States:")
print(missing_states if missing_states else "None")

print("\nUnexpected State Values:")
print(unexpected_values if unexpected_values else "None")

print("===============================================")
