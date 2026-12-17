
# Nassau Logistics Intelligence

**End-to-End Business Analytics, Factory Performance & Geographic Route Intelligence**

An end-to-end data analytics project focused on evaluating factory performance, product profitability, regional sales distribution, and factory-to-customer routes for Nassau Candy Distributor.

The project transforms raw transactional data into validated analytical datasets, business insights, geographic comparisons, and an interactive Streamlit dashboard.

## Project Overview

Nassau Logistics Intelligence analyzes business performance across factories, products, customers, countries, regions, and states/provinces.

The project focuses on:
- Factory-wise sales and profitability.
- Product-level performance and gross profit margins.
- Regional and state-level business performance.
- Factory-to-customer geographic route analysis.
- Data quality validation and financial reconciliation.
- Interactive business intelligence through Streamlit.

## Dataset Overview

| Metric | Value |
|---|---:|
| Total Records | 10,194 |
| Countries | 2 |
| Factories | 5 |
| Products | 15 |
| Unique Orders | 8,549 |
| Unique Customers | 5,044 |
| Total Sales | $141,783.63 |
| Gross Profit | $93,442.80 |
| Total Cost | $48,340.83 |
| Units Sold | 38,654 |

## Key Business Findings

- Total gross profit margin across the dataset is 65.91%.
- Lot's O' Nuts generates the highest factory sales and gross profit.
- Secret Factory has the highest average gross profit per unique order.
- Pacific is the highest-performing region by sales.
- California records the highest state-level sales.
- The analysis identifies 1,278 factory-customer geographic routes.
- Product-level analysis highlights differences in sales, units sold, and profitability.

## Data Quality Considerations

The original source file is tab-separated (`.tsv`) and contains dates in `DD-MM-YYYY` format.

The audit identified a significant date anomaly:
- Order dates range from 2024 to 2025.
- Ship dates range from 2026 to 2030.
- All 10,194 records show unusually long order-to-ship intervals.

The original dates have been preserved without unsupported corrections.

**Important limitation:** Shipping lead-time, delivery efficiency, delay, and ship-mode performance conclusions are excluded until the source date issue is clarified.

Sales, profit, product, factory, customer-route, and geographic analyses are retained with the documented data-quality limitation.

## Technology Stack

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Matplotlib
- Seaborn
- SciPy

## Interactive Dashboard

The Streamlit dashboard contains five analytical pages:

1. Executive Overview
2. Factory Performance
3. Product Analytics
4. Regional & State Analytics
5. Customer Route Analysis

The dashboard includes interactive filters, business KPIs, charts, and detailed analytical tables.

## Project Structure

```text
nassau-logistics-intelligence/
│
├── dashboard/
│   ├── app.py
│   └── pages/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
├── reports/
├── sql/
├── src/
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation & Execution

Clone the repository and navigate to the project directory.

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the data audit:

```bash
python src/data_audit.py
```

Launch the Streamlit dashboard:

```bash
python -m streamlit run dashboard/app.py
```

## Analytical Outputs

The `reports/` directory contains:
- Data quality audit and documentation.
- Factory performance findings.
- Product performance findings.
- Profit margin analysis.
- Regional and state sales findings.
- Factory-state geographic comparisons.
- Customer route analysis.
- Interactive geographic visualizations.

## Project Status

- [x] Source data audit and validation
- [x] Date anomaly investigation and documentation
- [x] Factory-product mapping validation
- [x] Factory performance analysis
- [x] Product performance analysis
- [x] Profit margin analysis
- [x] Regional and state analysis
- [x] Factory-state geographic analysis
- [x] Customer route analysis
- [x] Interactive Streamlit dashboard
- [ ] SQL analysis layer
- [ ] Automated test suite
- [ ] Final portfolio documentation and presentation

## Data Integrity

Financial totals are validated against the source dataset. Original date values are preserved, and analytical limitations are explicitly documented to avoid unsupported operational conclusions.

---

**Nassau Logistics Intelligence**  
*Turning business data into actionable insights.*

# nassau-logistics-intelligence
End-to-end logistics and business performance analytics for Nassau Candy Distributor.

