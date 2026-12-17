# \# Factory-to-State Performance Analysis

# 

# \## 1. Analysis Overview

# 

# This analysis evaluates factory-level business performance across customer states and provinces using the audited dataset.

# 

# \- \*\*Total Factory-State-Country Combinations:\*\* 196

# \- \*\*Geographic Scope:\*\* United States and Canada

# \- \*\*Total Records Analyzed:\*\* 10,194

# \- \*\*Factories Analyzed:\*\* 5

# \- \*\*Metrics:\*\* Sales, Gross Profit, Cost, Units, Orders, Customers, and Gross Profit Margin.

# 

# \## 2. Key Findings

# 

# \### 2.1 Leading Factory-State Combination

# 

# \*\*Lot's O' Nuts – California, United States\*\*

# 

# \- Sales: $15,044.90

# \- Gross Profit: $10,401.00

# \- Unique Orders: 944

# \- Unique Customers: 718

# \- Gross Profit Margin: 69.13%

# 

# \### 2.2 Second Leading Combination

# 

# \*\*Wicked Choccy's – California, United States\*\*

# 

# \- Sales: $11,394.00

# \- Gross Profit: $7,421.32

# \- Unique Orders: 689

# \- Unique Customers: 594

# \- Gross Profit Margin: 65.13%

# 

# \### 2.3 Other Important Markets

# 

# \- Lot's O' Nuts – New York

# \- Lot's O' Nuts – Texas

# \- Wicked Choccy's – New York

# \- Wicked Choccy's – Texas

# 

# These combinations also represent significant sales and gross profit contributions.

# 

# \## 3. Business Observations

# 

# 1\. California is the strongest sales market among the analyzed factory-state combinations for both Lot's O' Nuts and Wicked Choccy's.

# 2\. Lot's O' Nuts demonstrates a higher gross profit margin than Wicked Choccy's in the leading California combinations.

# 3\. Factory-state analysis helps identify geographically important markets and compare factory-level commercial performance.

# 4\. Combining factory and geographic dimensions provides a more detailed view of sales distribution than analyzing factories or states independently.

# 

# \## 4. Data Validation

# 

# The factory-state summary was validated against the audited source dataset.

# 

# | Validation Metric | Verified Total |

# |---|---:|

# | Factory-State-Country Combinations | 196 |

# | Total Records | 10,194 |

# | Total Sales | $141,783.63 |

# | Total Gross Profit | $93,442.80 |

# | Total Cost | $48,340.83 |

# | Total Units | 38,654 |

# 

# Country-wise record validation:

# 

# \- United States: 9,994 records

# \- Canada: 200 records

# 

# All aggregated financial and volume totals reconcile with the original dataset.

# 

# \## 5. Data Limitations

# 

# \- Factory-state combinations represent product-to-factory sales associations, not verified physical shipping routes.

# \- Factory locations and customer locations do not establish actual transportation paths.

# \- Delivery-time and transportation-efficiency conclusions are excluded because of the previously identified source date anomaly.

# \- No delivery dates have been manually or automatically corrected.

# 

# \## 6. Output

# 

# Generated dataset:

# 

# `data/processed/factory\_state\_summary.csv`

# 

# This file contains factory, country, state/province, order, customer, sales, gross profit, cost, units, and gross profit margin metrics.

# 

# \## 7. Analysis Status

# 

# \*\*Status: Completed and Validated\*\*

# 

# All 10,194 records are represented in the aggregated output, and financial totals reconcile with the audited dataset.

