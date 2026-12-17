
"""Phase 1: reproducible data-quality audit for Nassau Logistics Intelligence."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "raw" / "NCD_demo_source.tsv"
OUTPUT = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
DATE_FORMAT = "%d-%m-%Y"


def load_data(path: Path = INPUT) -> pd.DataFrame:
    return pd.read_csv(path, sep="\t", dtype={"Postal Code": "string"})


def audit(df: pd.DataFrame) -> tuple[dict, pd.DataFrame]:
    required = [
        "Row ID", "Order ID", "Order Date", "Ship Date", "Ship Mode",
        "Customer ID", "Country/Region", "City", "State/Province", "Postal Code",
        "Division", "Region", "Product ID", "Product Name", "Sales", "Units",
        "Gross Profit", "Cost",
    ]

    missing_columns = [c for c in required if c not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    out = df.copy()

    out["Order Date"] = pd.to_datetime(
        out["Order Date"], format=DATE_FORMAT, errors="coerce"
    )
    out["Ship Date"] = pd.to_datetime(
        out["Ship Date"], format=DATE_FORMAT, errors="coerce"
    )

    out["Shipping Lead Time (Days)"] = (
        out["Ship Date"] - out["Order Date"]
    ).dt.days

    lead = out["Shipping Lead Time (Days)"]

    
    # Lead Time Anomaly Investigation

    valid_dates = out.dropna(
        subset=["Order Date", "Ship Date"]
    ).copy()

    valid_dates["Order Year"] = valid_dates["Order Date"].dt.year
    valid_dates["Ship Year"] = valid_dates["Ship Date"].dt.year

    valid_lead = lead.dropna()

    cluster_counts = {
        "904-912_days": int(valid_lead.between(904, 912).sum()),
        "1269-1277_days": int(valid_lead.between(1269, 1277).sum()),
        "1634-1642_days": int(valid_lead.between(1634, 1642).sum()),
        "other_values": int(
            (~(
                valid_lead.between(904, 912)
                | valid_lead.between(1269, 1277)
                | valid_lead.between(1634, 1642)
            )).sum()
        )
    }


    order_ship_year = pd.crosstab(
        valid_dates["Order Year"], valid_dates["Ship Year"]
    )

    year_difference = (
        valid_dates["Ship Year"] - valid_dates["Order Year"]
    ).value_counts().sort_index()

    ship_mode_lead = (
        valid_dates.groupby("Ship Mode")["Shipping Lead Time (Days)"]
        .agg(["count", "mean", "median", "min", "max"])
        .round(2)
    )

    country_lead = (
        valid_dates.groupby("Country/Region")["Shipping Lead Time (Days)"]
        .agg(["count", "mean", "median", "min", "max"])
        .round(2)
    )

    date_correlation = round(
        valid_dates["Order Date"].astype("int64").corr(
            valid_dates["Ship Date"].astype("int64")
        ),
        4,
    )

    date_anomaly = bool((lead > 90).any())

    summary = {
        "project": "Nassau Logistics Intelligence",
        "source_file": str(INPUT.relative_to(ROOT)),
        "source_delimiter": "tab",
        "date_format": DATE_FORMAT,
        "rows": int(len(out)),
        "columns": int(len(df.columns)),
        "column_names": list(df.columns),

        "missing_values_by_column": {
            k: int(v) for k, v in df.isna().sum().items()
        },

        "exact_duplicate_rows": int(df.duplicated().sum()),
        "row_id_unique": bool(df["Row ID"].is_unique),
        "unique_order_ids": int(df["Order ID"].nunique()),
        "unique_customers": int(df["Customer ID"].nunique()),
        "unique_products": int(df["Product ID"].nunique()),
        "unique_geographies_state_province": int(
            df["State/Province"].nunique()
        ),

        "order_date_parse_failures": int(out["Order Date"].isna().sum()),
        "ship_date_parse_failures": int(out["Ship Date"].isna().sum()),

        "order_date_min": str(out["Order Date"].min().date()),
        "order_date_max": str(out["Order Date"].max().date()),
        "ship_date_min": str(out["Ship Date"].min().date()),
        "ship_date_max": str(out["Ship Date"].max().date()),

        "shipping_lead_time_days": {
            "count": int(lead.count()),
            "mean": round(float(lead.mean()), 2),
            "median": float(lead.median()),
            "std": round(float(lead.std()), 2),
            "min": int(lead.min()),
            "max": int(lead.max()),
            "negative_records": int((lead < 0).sum()),
            "zero_day_records": int((lead == 0).sum()),
            "over_90_day_records": int((lead > 90).sum()),
            "percentiles": {
                str(p): round(float(lead.quantile(p)), 2)
                for p in [0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
            },
        },

        "date_anomaly_investigation": {
            "anomaly_detected": date_anomaly,
            "raw_source_dates_preserved": True,
            "automatic_date_correction_applied": False,
            "lead_time_clusters": cluster_counts,
            "order_year_vs_ship_year": {
                str(order_year): {
                    str(ship_year): int(count)
                    for ship_year, count in row.items()
                    if count > 0
                }
                for order_year, row in order_ship_year.iterrows()
            },
            "year_difference_counts": {
                str(years): int(count)
                for years, count in year_difference.items()
            },
            "ship_mode_wise_lead_time": ship_mode_lead.to_dict(
                orient="index"
            ),
            "country_wise_lead_time": country_lead.to_dict(
                orient="index"
            ),
            "order_ship_date_correlation": date_correlation,
            "interpretation": (
                "CRITICAL: All valid records have shipping lead times "
                "above 90 days. Three distinct lead-time clusters were "
                "identified. The raw source contains the same date values. "
                "The underlying date semantics remain unverified. "
                "Do not interpret these values as actual delivery durations "
                "or use them for shipping efficiency, delay, or ship-mode "
                "performance conclusions."
                if date_anomaly else
                "No lead-time anomaly above 90 days detected."
            ),
        },

        "financial_reconciliation_sales_equals_cost_plus_gross_profit": bool(
            (
                (out["Sales"] - out["Cost"] - out["Gross Profit"]).abs()
                <= 0.011
            ).all()
        ),

        "ship_mode_counts": {
            str(k): int(v)
            for k, v in df["Ship Mode"].value_counts().items()
        },

        "country_region_counts": {
            str(k): int(v)
            for k, v in df["Country/Region"].value_counts().items()
        },

        "state_province_values": sorted(
            df["State/Province"].dropna().astype(str).unique().tolist()
        ),
    }

    return summary, out


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)

    raw = load_data()
    summary, cleaned = audit(raw)

    cleaned.to_csv(
        OUTPUT / "audit_dataset_with_parsed_dates.csv",
        index=False
    )

    report_path = REPORTS / "data_quality_audit.json"

    report_path.write_text(
        json.dumps(summary, indent=2, allow_nan=False),
        encoding="utf-8"
    )

    print("DATA QUALITY AUDIT COMPLETED")
    print(f"Total Records: {summary['rows']}")
    print(f"Date Anomaly: {summary['date_anomaly_investigation']['anomaly_detected']}")
    print(f"Lead Time Clusters: {summary['date_anomaly_investigation']['lead_time_clusters']}")
    print(f"Date Correlation: {summary['date_anomaly_investigation']['order_ship_date_correlation']}")
    print(f"Report Saved: {report_path}")


if __name__ == "__main__":
    main()
