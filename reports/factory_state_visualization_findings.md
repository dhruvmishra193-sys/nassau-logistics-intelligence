\# Factory-State Visualization Findings



\## 1. Analysis Overview



This analysis presents factory-wise sales and gross profit comparisons across geographic areas in the United States and Canada.



The visualizations use country-specific geographic labels to distinguish states and provinces accurately.



\*\*Source Dataset:\*\* `data/processed/factory\_state\_summary.csv`



\*\*Source Script:\*\* `src/factory\_state\_visualization.py`



\## 2. Visualization Details



\### Sales Comparison



\- Chart Type: Interactive Grouped Bar Chart

\- X-axis: Country - State/Province

\- Y-axis: Total Sales ($)

\- Grouping: Factory

\- Hover Details:

&#x20; - Country/Region

&#x20; - State/Province

&#x20; - Unique Orders

&#x20; - Unique Customers

&#x20; - Total Units

&#x20; - Gross Profit Margin



\### Gross Profit Comparison



\- Chart Type: Interactive Grouped Bar Chart

\- X-axis: Country - State/Province

\- Y-axis: Total Gross Profit ($)

\- Grouping: Factory

\- Hover Details:

&#x20; - Country/Region

&#x20; - State/Province

&#x20; - Unique Orders

&#x20; - Total Sales

&#x20; - Gross Profit Margin



\## 3. Geographic Scope



The analysis includes:



\- United States

\- Canada



\*\*Total Unique Geographic Labels: 59\*\*



Each geographic label combines Country/Region and State/Province to prevent identically named locations from being merged across countries.



Example:

\- United States - California

\- Canada - \[Province Name]



\## 4. Data Validation



| Metric | Validated Result |

|---|---:|

| Factory-State/Province Combinations | 196 |

| Unique Geographic Labels | 59 |

| Total Source Records | 10,194 |

| Total Sales | $141,783.63 |

| Total Gross Profit | $93,442.80 |

| Total Cost | $48,340.83 |

| Total Units | 38,654 |



Financial and record totals reconcile with the audited source dataset.



\## 5. Output Files



Generated interactive HTML visualizations:



\- `reports/factory\_state\_sales\_comparison.html`

\- `reports/factory\_state\_profit\_comparison.html`



Source script:



\- `src/factory\_state\_visualization.py`



\## 6. Analytical Findings



\- Both visualizations compare factory-level commercial performance across 59 geographic labels.

\- Country-specific labels improve geographic identification.

\- Grouped bars allow comparison of sales and gross profit across factories.

\- Hover information provides additional business performance metrics.



\## 7. Analytical Limitations



\- These charts analyze commercial performance, not physical transportation routes.

\- They do not measure transportation distance, delivery speed, or actual shipping efficiency.

\- Source shipping dates contain a significant data-quality anomaly documented in `data\_quality\_notes.md`.

\- Shipping performance conclusions should not be drawn from the current dataset.



\## 8. Status



\*\*Status: Completed\*\*



Both interactive HTML visualizations were successfully generated and verified.



Geographic labeling was updated to distinguish countries and their respective states or provinces.

