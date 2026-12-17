\# US State Sales Map



\## 1. Overview



This analysis presents an interactive geographic visualization of sales performance across the United States using Plotly Choropleth Maps.



The map helps identify state-level sales distribution and compare commercial performance geographically.



\## 2. Map Configuration



\- \*\*Visualization Type:\*\* Interactive Choropleth Map

\- \*\*Geographic Scope:\*\* United States

\- \*\*Location Mode:\*\* USA State Codes

\- \*\*Color Metric:\*\* Total Sales

\- \*\*Visualization Library:\*\* Plotly Express

\- \*\*Map Format:\*\* Interactive HTML



\## 3. Key Findings



\### Leading Sales State: California



\- Total Sales: $27,917.40

\- Gross Profit: $18,479.42

\- Unique Orders: 1,686

\- Unique Customers: 1,021

\- Total Units: 7,667



California represents the highest-sales state in the analyzed US dataset.



Other important sales markets include:



\- New York: $15,541.03

\- Texas: $13,416.09

\- Pennsylvania: $8,027.03

\- Washington: $6,921.15



\## 4. Geographic Coverage



\- 49 states contain records in the dataset.

\- Alaska and Hawaii have no available records.

\- District of Columbia is excluded from the 50-state map because it is a federal district, not a state.

\- No artificial geographic records have been added.



\## 5. Data Validation



The map source dataset was validated before visualization.



| Validation Metric | Result |

|---|---:|

| State Records | 49 |

| Missing State Names | 0 |

| Total US Sales | $138,830.34 |

| Highest Sales State | California |

| California Sales | $27,917.40 |



All state names were successfully mapped to their corresponding US state abbreviations.



\## 6. Interactive Features



The map provides:



\- State-level sales visualization.

\- Color intensity representing total sales.

\- Hover-based state identification.

\- Total sales information.

\- Unique order counts.

\- Unique customer counts.

\- Total units sold.



\## 7. Output



Generated interactive map:



`reports/us\_state\_sales\_map.html`



Source dataset:



`data/processed/us\_state\_summary.csv`



\## 8. Technical Implementation





